# Klangkerne V2 round 6: pose-to-ear pushed further; what the minimum-phase Hallraum profile costs

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: **Proposed, awaiting Francis.** Every figure is this thread's estimate for the coordinator to check.

Purpose check: both items add detail to K16 (the late HOA rotation) and to V1's Hallraum. Neither shifts the purpose of the tile.

## 1. Cutting the 1.0 ms pose stage

### 1a. Physical latency with an 8 kHz IMU

Round 5 allowed 1.0 ms for the pose stage: IMU at 1 kHz, about 0.5 ms average sample age, plus fusion and transport. Wired or on-device pose (wired headset, or the headset itself carrying the IMU on a wired link) changes as follows.

| Stage | Round 5 | Round 6 |
|---|---|---|
| IMU sample age | ~0.5 ms (1 kHz) | **0.0625 ms** average (8 kHz, 0.125 ms period) |
| Fusion (gyro integration, orientation filter) | in 1.0 ms | ~0.05 ms (fixed-function on a Klang Core) |
| Transport, wired (USB isochronous 125 µs microframe, or I/O-tile path) | in 1.0 ms | ~0.06 ms average |
| **Pose stage total** | **1.0 ms** | **≈0.17 ms** |
| Micro-block | 0.33 ms (16 samples) | **0.17 ms** (8 samples) |
| Hallraum, low-latency profile | 0.95 ms | 0.95 ms |
| **Head turn to ear, physical** | **2.3 ms** | **≈1.3 ms** |

*Superseded for wired head tracking by round 8's Stream profile: ≈0.36 ms (≈0.53 ms with look-ahead).*

The 8-sample micro-block raises Klang Core scheduling overhead. HWTD uses it only while the sound field is being rotated, not for plain playback.

### 1b. Pose prediction: aim the rotation at the moment the sound reaches the ear

**Method.** The rotation (K16) does not use the newest measured pose. It uses the pose **predicted for the time that sample reaches the eardrum** (t_ear), extrapolated with a small Kalman-style predictor from gyro rate and angular acceleration.

**Error budget.** With rate-based (constant-velocity) prediction, error ≈ ½·α·t².
- Peak head angular acceleration is roughly 3,000–6,000 °/s².
- The minimum audible angle at the front is about 1°.

| Prediction horizon | Error at 6,000 °/s² |
|---|---|
| 1.3 ms (wired, above) | ≈0.005° |
| 5 ms | ≈0.075° |
| 15 ms | ≈0.7° |

**Result.** On a wired path, the error left after prediction is about 200× below the minimum audible angle. Effective head-turn-to-ear, as perceived, is about zero. The physical figure stays 1.3 ms.

**Wireless headsets** (K12 Wi-Fi path or LE Audio) add an uplink for pose and a downlink for audio. On Wi-Fi each is about 1–2 ms if the R-TWT target holds (overnight XB6 marks sub-2 ms as uncertain), so the physical total is about 4–6 ms. Prediction across 6 ms leaves about 0.1° of error, still well under 1°.

**Speakers (K7).** Head pose comes from the IPU camera at 60–120 fps, so 8–17 ms old. Prediction to t_ear keeps the error near or under 1° up to about 15 ms. Beyond that, K7 widens the crosstalk-cancellation sweet spot rather than trusting the prediction.

**Abrupt stops.** When the head stops suddenly, a rate predictor overshoots. The predictor shortens its horizon when jerk is high, and blends back to measured pose within one micro-block.

**Precedent.**
- VR late-latching and asynchronous timewarp with pose prediction (Oculus/Meta), which renders to predicted display time.
- Head-tracked spatial audio on earbuds.
- Ambisonic rotation, as in K16.

**Cost on Klangkerne.**
- Predictor at 8 kHz: a few kFLOP per pose, about 0.02 mW.
- The 8-sample micro-block adds scheduling overhead only while rotating, estimated at under 0.1 mW.
- The IMU's own power (about 1 mW at 8 kHz output rate on MEMS parts) sits in the headset, not on Klangkerne.

**Must come true.**
- Headsets offer an 8 kHz gyro stream (shipping MEMS IMUs reach about 6.4 kHz gyro output; 8 kHz is a small step).
- The pose link is isochronous.
- The predictor is tuned per headset mass, which ties to the H2 fingerprint and V1's signed profiles.

### 1c. Updated pose-to-ear table (Klangkerne side, HOA field)

| Case | Physical | Perceived, after prediction |
|---|---|---|
| Round 5 | 2.3 ms | — |
| Wired, 8 kHz IMU | **≈1.3 ms** | ≈0 (error ≈0.005°) |
| Wi-Fi headset | ≈4–6 ms | ≈0 (error ≈0.1°) |
| Speakers with camera pose | 8–17 ms | ≤ about 1° up to 15 ms |

All rows meet Sonoral's 3.0 ms target, physically on wired and perceptually on wireless.

## 2. What the minimum-phase Hallraum profile costs in quality

The low-latency profile turns the 1,024-tap transducer inversion into its minimum-phase equivalent. Because its energy concentrates in the first taps, it can be cut to 512 taps.

| Property | Linear-phase (V1 "phase correction" tier) | Minimum-phase (low-latency profile) |
|---|---|---|
| Magnitude correction | exact | **exact; ≤0.1 dB error at 512 taps** (estimate) |
| Bulk delay | ≈10.7 ms (half of 1,024 taps at 48 kHz) | ≈0 |
| Pre-ringing on sharp corrections | yes (can be audible) | **none** |
| Excess-phase correction (cup reflections, ear-canal resonances) | yes | **no**: a minimum-phase filter cannot undo non-minimum-phase behaviour |
| Taps and power | 1,024 | 512 (about half) |

**The quality cost is the uncorrected excess phase only.**
- On headphones, excess phase sits mostly above about 5 kHz (cup and pinna reflections). The residual group-delay error there is estimated at ≤0.2 ms.
- Published group-delay audibility thresholds (Blauert and Laws, 1978) are around 1–2 ms in the mid band. The residual is below them (estimate, for coordinator check).
- Most of the driver's own response is minimum-phase already, so magnitude correction does most of the work.

**Proposed mixed-phase window.** A short look-ahead all-pass section, about 16 taps or 0.33 ms, corrects the strongest high-frequency excess-phase features.
- Low-latency profile latency: 0.95 → about 1.3 ms. Wired pose-to-ear: about 1.3 → about 1.6 ms physical, still about 0 perceived.
- Residual excess-phase error: estimated ≤0.1 ms.

**Profile choice is per use, made through Sonica/HWTD.**

| Profile | Used for | Latency |
|---|---|---|
| Low-latency (minimum-phase + mixed-phase window) | Head tracking, games, AcoustX listener paths | ≈1.3 ms |
| Studio (V1's full linear-phase "phase correction") | Music, film, audiophile playback with no head tracking (K14 direct path) | ≈10.7 ms bulk delay; harmless with no head motion to follow |

This keeps V1's "Full 1,024-tap FIR inversion + phase correction" intact for the case it was written for.

**Must come true.**
- Signed first-party profiles (V1) include both the minimum-phase and the linear-phase versions, plus the mixed-phase window coefficients.
- Listening tests confirm the excess-phase residual is inaudible.
