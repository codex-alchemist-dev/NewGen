# Klangkerne V2 · Round 8 (Dec 17 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: everything here is **Proposed**. Nothing is kept until Francis decides.
This round answers three asks from Sonoral V2 (PR 555: sonoral-round-3.md Q9, C3/X19, B1), relayed by the coordinator.

---

## 1. (a) Per-sample Hallraum profile: wired head turn to ear, toward about 0.6 ms

### 1a. What changes
Round 6 ran the head-tracked path on 8-sample micro-blocks, and Hallraum's low-latency profile was block-processed (0.95 ms). The **Stream profile** (proposed) runs the whole head-tracked output path one sample at a time:

1. **K16 HOA rotation, per sample.** The rotation matrix (real spherical harmonics, block-diagonal by order: Σ(2l+1)² = **680 MACs per sample** at 7th order) is rebuilt at every 8 kHz pose sample and linearly interpolated across the 6 audio samples between pose samples. At 400 °/s the head moves 0.05° per pose sample, so linear interpolation is exact enough.
2. **HOA-to-binaural decode with a zero-delay head.** The 64-channel × 2-ear × 256-tap decode keeps K4's partitioned FFT for the tail. The first **16 taps per channel run in direct form** (Gardner zero-delay convolution), so the decode adds no block delay. 16 × 64 × 2 = **2,048 MACs per sample**.
3. **Hallraum minimum-phase inversion, per sample.** The 512-tap minimum-phase filter from round 6 runs in direct form: 512 × 2 = **1,024 MACs per sample**, with no buffering.
4. **Minimum-phase interpolation into S-Master Drive.** The oversampling filter feeding the PWM stage switches from linear-phase to minimum-phase. Linear-phase sharp interpolators on today's DACs add tens of samples of delay; a minimum-phase interpolator adds a few samples (estimate ≈0.1 ms). About **512 MACs per input sample** for an 8× polyphase stage.

These four stages run on a small fixed-function **Stream Lane** in the Hallraum domain (one of V1's four power domains), not on the Klang Cores. Cores cannot take a job every 20.8 µs efficiently.

### 1b. Waterfall (wired analog headphones from Klangkerne's own S-Master output, IMU on a wired link)

| Stage | Round 6 | Stream profile |
|---|---|---|
| IMU sample age (8 kHz) | 0.0625 | 0.0625 |
| Fusion | 0.05 | 0.05 |
| Transport, wired | 0.06 | 0.06 |
| HOA rotation | 0.17 (8-sample micro-block) | **0.021** (1 sample) |
| Binaural decode | inside the block | **0** added (zero-delay head) |
| Hallraum output | 0.95 (block-processed low-latency profile) | **≈0.02** (per sample, minimum phase) |
| Interpolation into PWM | inside 0.95 | **≈0.10** (minimum-phase, estimate) |
| Sample output | inside 0.95 | 0.021 |
| Driver + 1 cm to the eardrum | 0.03 | 0.03 |
| **Total, physical** | **≈1.3 ms** | **≈0.36 ms** |
| With an 8-tap mixed-phase look-ahead (option, below) | ≈1.6 ms (16-tap) | **≈0.53 ms** |

Both Stream rows are under Sonoral's 0.6 ms ask. The pose stage (0.17 ms) is now about half of the total.

**Not covered:** USB or Bluetooth digital headsets add their own transport (≥1 USB microframe, 0.125 ms) and their own DAC filter. The ≈0.36 ms figure holds only for Klangkerne's own analog output.

### 1c. Quality cost
| Item | Cost |
|---|---|
| No look-ahead | The excess-phase part of the transducer (cup and pinna reflections, mostly above ~5 kHz) stays uncorrected: residual group-delay error ≤0.2 ms (round 6 estimate), below published audibility thresholds of about 1–2 ms. Magnitude correction stays exact (≤0.1 dB at 512 taps). |
| 8-tap look-ahead option (+0.17 ms) | Corrects the strongest high-frequency excess-phase features. Residual estimated ≤0.15 ms. |
| Minimum-phase interpolator | Same magnitude response, no pre-ringing. Its phase is non-linear near the top of the band (estimated group-delay spread ~0.1 ms above 15 kHz). |
| Rotation interpolation | Error under 0.01° between pose samples at 400 °/s. |

The Studio profile (V1's full linear-phase "phase correction") is unchanged for playback with no head motion.

### 1d. Cost
- About 4,260 MACs per sample ≈ **205 MMAC/s ≈ 0.41 mW** at 2 pJ/MAC (14A-E), only while head tracking is active. HWTD powers the Stream Lane down otherwise.
- Area: about 16 MAC units plus control, estimate **<0.02 mm²** on 14A-E. Coefficient memory already exists (round 3 decode set, Hallraum profiles).

### 1e. Must come true
- Signed first-party profiles carry the minimum-phase 512-tap set (round 6) and the minimum-phase interpolator coefficients.
- The pose link delivers samples isochronously at 8 kHz (round 6).
- Listening tests confirm the excess-phase residual is inaudible.

**Precedent:** Gardner, "Efficient convolution without input-output delay" (JAES 1995); minimum-phase "short delay" digital filters on shipping audio DACs; sample-by-sample DSP in hearing aids and ANC, where whole paths run in well under 1 ms.

---

## 2. (b) Tier-Invariant bit-exactness: K15 in fixed point, mix in source-ID order

**Confirmed, both items, at near-zero cost.**

### 2a. K15 Doppler ASRC in fixed point
- **Ratio.** SoRT's delay taps are fixed point with 1/64-sample resolution (Sonoral R6). Per block, Δdelay is an integer count of 1/64 samples. The ratio is 1 − Δdelay / (64 × 128). Because 128 is a power of two, the per-sample ramp of the ratio across the block is an exact shift, so the ratio sequence is bit-identical on every tier.
- **Phase accumulator.** 64-bit, Q32.32 (32 integer bits for the sample index, 32 fraction bits). Phase error from the 32-bit fraction: 2⁻³² samples = 4.9 × 10⁻¹⁵ s. On a full-scale 20 kHz tone that is about −184 dB, well below K15's −150 dB target. The accumulator drifts the same way on every tier, so the drift is deterministic too.
- **Filter.** The polyphase coefficients and the coefficient interpolation are fixed point, with a 56-bit accumulator.
- **Cost:** none in area or power. A 64-bit integer phase adder per stream costs less than an FP32 path. K15 was planned as fixed-function anyway (round 3).

### 2b. Mix summed in source-ID order
- K4 sums sources in the frequency domain in FP32. Floating-point addition is not associative, so the order changes the bits.
- In Tier-Invariant mode, HWTD gives the frequency-domain sum to **one Klang Core**, and that core sums in source-ID order. The work is small: 64 sources × 129 bins × 2 ears per 2.67 ms block ≈ 6 M complex adds per second, a few % of one core.
- Per-source work (FFT, multiply by the IR) is already a fixed sequence on one core, so it is identical on every tier. The Klangkerne tile is the same on every SKU (V1), so the same order gives the same bits.
- **Cost:** about +0.01 mW and up to about 20 µs added inside the block (serial sum instead of parallel), no added block latency.
- **Stronger option (not needed for the ask):** sum in 48-bit integer per bin. Integer addition is associative, so any order gives the same bits and the sum can stay parallel. Cost about +0.02 mW.

### 2c. Three more conditions found while checking (needed for the bits to match)
1. **IR swap point.** Sonoral's Race mode lets an IR land early and be picked up at the next 64-sample partition (R5). Which partition depends on how fast the trace finished, and that differs by tier. **In Tier-Invariant mode the IR swap must happen at a fixed partition** (the block boundary), whatever the finish time. Race can still run to save latency for non-TI titles. This conflicts with sonoral-round-3 C3's line "Race still allowed" and needs Sonoral's agreement.
2. **Tiefton Live (K13) swaps** must also land on a fixed block boundary counted from the geometry event, not when the solve finishes.
3. **Measurement point.** "Mix output" means after the source sum, FDN and Tiefton, and **before** Hallraum, K18 loudness compensation and the H1–H5 headphone stages. Those depend on the attached device and the user's volume, so they differ per user by design.

---

## 3. (c) Tiefton mode count for 200–300 Hz

### 3a. How many modes there are
Counted exactly for rigid rectangular rooms (c = 343 m/s). Sonoral's coarse finite-difference solve found 48 modes reach about 128 Hz. The exact count agrees: the 48th mode of a 6 × 5 × 3.33 m room (100 m³) is at **140 Hz**.

| Room | to 180 Hz | to 200 Hz | to 220 Hz | to 250 Hz | to 300 Hz |
|---|---|---|---|---|---|
| 26 m³ (3.5 × 3.0 × 2.5) | 30 | — | 49 | 68 | 109 |
| **100 m³ (6 × 5 × 3.33)** | 95 | **116** | 159 | 220 | **366** |
| 300 m³ | 249 | — | 433 | 619 | 1,029 |
| 1,000 m³ | 751 | — | 1,322 | 1,894 | 3,195 |

Counting every mode one by one, 200–300 Hz in a 100 m³ room needs **116–366 resonators**, and big rooms need thousands.

### 3b. Why the count does not need to grow with the room
Above the **Schroeder frequency**, f_s ≈ 2000·√(T60 / V), modes overlap. Each mode is about 2.2 / T60 Hz wide, wider than the spacing between modes. Separate modes can no longer be heard or measured there. Only their combined response matters, and one resonator per mode bandwidth reproduces it.

Proposed bank: **discrete modes up to f_s**, plus **cluster resonators spaced one mode bandwidth apart from f_s to the top frequency.**

| Room | T60 | f_s | Discrete modes | Clusters to 300 Hz | **Total to 220 Hz** | **Total to 300 Hz** |
|---|---|---|---|---|---|---|
| 26 m³ | 0.5 s | 276 Hz | 49 / 86 | 5 | 49 | 91 |
| 100 m³ | 0.5 s | 141 Hz | 48 | 36 | 66 | 84 |
| 100 m³ | 0.8 s | 179 Hz | 91 | 44 | 106 | 135 |
| 100 m³ | 1.5 s | 245 Hz | 159–207 | 38 | 159 | 245 |
| 1,000 m³ | 0.8 s | 57 Hz | 35 | 89 | 94 | 124 |
| 6,000 m³ | 1.5 s | 32 Hz | 36 | 183 | 164 | 219 |

**Reading:**
- **128 resonators** cover 220–300 Hz for any room size up to T60 ≈ 0.8 s (living rooms, offices, most game spaces).
- **256** cover very live rooms (T60 ≈ 1.5 s, halls and churches) to 300 Hz.
- V1's "up to 48 modes" matches the **discrete** modes below f_s of a typical 100 m³ room (48 at T60 0.5 s). V1's number is right for that part. The gap is only the band between f_s and the 220 Hz top of V1's 140–220 Hz blend.

### 3c. K19. Tiefton Deep Bank (proposed)
- **Bank size scales with the room:** 48 (V1) is the floor. HWTD sizes the bank per zone from V and T60, up to 128 by default and 256 for live rooms (Klang Core allocation, K1).
- **Cluster resonators:** their frequencies are spaced one mode bandwidth apart. For baked game rooms, their gains are statistical (correct modal density and decay, with decay taken from SoRT S7's envelopes). For the real room (K8 Room Fit) they are fitted from the measurement.
- **The FEM solve stays small:** Lanczos only finds the discrete modes below f_s, typically ≤50 and at worst ~200. This keeps K13's runtime re-solve near its round 1 size. Correction to round 1 K13: its "48 modes to 200 Hz" sizing was wrong; 48 modes reach about 140 Hz in 100 m³.
- **Multirate:** Tiefton runs at 3 kHz (48 kHz ÷ 16), which is plenty for content under 300 Hz.
  - Cost per zone and listener at 256 resonators: source injection 64 × 256 × 3 kHz ≈ 49 MMAC/s, resonators ≈ 3 MMAC/s, ear outputs ≈ 1.5 MMAC/s, ≈ **54 MMAC/s ≈ 0.11 mW**. That is below V1's 0.9 mW Tiefton line. At the full 48 kHz rate it would be about 1.7 mW.
  - **Latency of the decimation filters is hidden:** the minimum-phase decimator and interpolator add ≈1–2 ms at bass frequencies. SoRT passes every source's direct-path delay to Tiefton (Sonoral B2), so Tiefton subtracts its own filter delay from that path delay, and the bass still starts on the same sample as the direct sound. This works for sources farther than ≈0.7 m (2 ms × 343 m/s). Nearer sources run their bank at 12 kHz (÷4, ≈0.3 ms ≈ 10 cm).
- **Memory:** 256 × 6 B ≈ 1.5 KB per zone (V1: 288 B for 48).
- **V1 check:** keeps Tiefton's modal form, V1's 180 Hz crossover, the 24 dB/oct blend and the 48-mode baked LUT as the discrete part. It adds detail to how the 140–220 Hz blend is covered. The point of the tile does not change.
- **Precedent:** Schroeder frequency (Schroeder and Kuttruff, 1962); modal synthesis with resonator banks; statistical room-acoustics models above f_s; multirate filter banks in low-frequency room correction.
- **Must come true:** cluster resonators must reproduce the 140–220 Hz response within about ±1 dB (to check against a full-mode reference with the FEM). Bake tools must export T60 per zone (SoRT S7 already carries decay envelopes).

**New V1 conflict #19 (logged in v1-conflicts.md).**

---

## 4. Shared pose from the Vision/XR tile (new-pages pitch P3, PR 568)

**Answer: yes, Klangkerne can take its pose from the shared source, under three conditions. Klangkerne keeps its own fusion as the fallback for audio-only listening.**

### 4a. Format: publish the predictor state, not a finished pose
- P3 says each consumer "asks for the pose" at its own time: band scan time for the display, ear time for audio. Klangkerne needs that pose **per sample** (Stream profile, §1), at 48 kHz. A request-and-reply link per sample would add a round trip every 20.8 µs.
- So the tile should **publish its predictor state**, and each consumer evaluates the prediction itself: θ(t) = θ₀ + ω·Δt + ½·α·Δt² (round 7 §1). Evaluating that on Klangkerne is a handful of MACs per sample.
- **Proposed record, sent at every 8 kHz IMU update (48 B):**

| Field | Format |
|---|---|
| Timestamp | 64-bit, on the shared package timebase |
| Orientation | quaternion, 4 × 32-bit fixed point (Q1.30) |
| Angular rate ω | 3 × 32-bit fixed point |
| Angular acceleration α | 3 × 32-bit fixed point |
| Flags | horizon cap (abrupt-stop rule, round 6), sequence number |

- Bandwidth: 48 B × 8 kHz ≈ **384 KB/s**, negligible on any package link.

### 4b. Latency
- The Stream profile's wired head turn to ear is ≈0.36 ms, with ≈0.17 ms in the pose stage (§1b). The shared path must not add to that.
- **Condition 1:** the hop from the Vision/XR tile (06E, per P3) to Klangkerne (14A-E) must stay under about **10 µs**. Otherwise it adds ≥3% to the 0.36 ms figure. Thread Director V2 round 3 (PR 525, `technology/thread-director/v2-notes.md`) sources a fabric hop at **≤10 ns**, so the condition holds with about 1,000× margin (coordinator, Dec 17). The Vision/XR tile itself is still only a pitch.
- **Condition 2:** both tiles must stamp time on one shared timebase. Klangkerne is the system audio clock master (K12), so the timestamp must convert exactly to sample time. A common package time counter that both tiles read is enough.
- **Condition 3:** the IMU stream must reach the Vision/XR tile as directly as it reaches Klangkerne today: isochronous and not batched. P3's own "What has to come true" already lists this.

### 4c. When Klangkerne uses which source (HWTD decides)
| Case | Pose source | Why |
|---|---|---|
| XR headset or XR window (picture and sound turn together) | **Shared P3 state** | One estimate, so picture and sound cannot disagree |
| Headphones with head tracking, no XR picture | **Klangkerne's own fusion** (round 6, ≈0.05 ms, ≈0.02 mW) | Waking a 4–8 mm² vision tile only to track a head for audio would cost far more than 0.02 mW |
| Speakers with camera pose (K7) | **Shared P3 state** (P4) | The camera prediction is done once for every consumer |

- Both sources run **the same predictor** (round 7: constant acceleration, 4 ms slope window, horizon cap on abrupt stops). So a handover between them is seamless: it happens at a pose-sample boundary, and the two estimates agree to well under 0.001°.
- **Tier-Invariant mode (§2):** pose is user input and lies outside the determinism boundary in either case.

### 4d. Cost
- Taking the shared state: an 8 kHz record reader plus per-sample evaluation, ≈0.01 mW. Klangkerne's own fusion powers down while the shared state is used, saving ≈0.02 mW.
- No change to V1. Pose tracking is a V2 addition on both sides.

---

## 5. Roll-up of this round

| Item | Power | Area | Latency |
|---|---|---|---|
| Stream profile (head tracking only) | ≈0.41 mW | <0.02 mm² | wired head turn to ear ≈1.3 → **≈0.36 ms** (≈0.53 ms with look-ahead) |
| Tier-Invariant: K15 fixed point + ordered sum | ≈+0.01 mW | 0 | 0 added block latency |
| K19 Tiefton Deep Bank (256, multirate) | ≈0.11 mW per zone and listener (V1 line 0.9 mW) | ~1.5 KB per zone | 0 (filter delay hidden in path delay) |

Questions for the coordinator: (0) answered: hop ≤10 ns per PR 525 (§4b). (1) Sonoral must agree to the fixed IR swap point in Tier-Invariant mode (§2c). (2) The Stream profile names a new fixed-function lane inside V1's Hallraum power domain. Does this need Francis, or is it a detail?
