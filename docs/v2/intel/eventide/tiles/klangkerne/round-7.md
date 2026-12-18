# Klangkerne V2 · Round 7 (Dec 17 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: everything here is **Proposed**. Nothing is kept until Francis decides.
Follows round 6 (pose-to-ear). Coordinator check on round 6: ½·6000·(1.3 ms)² ≈ 0.005° accepted; asked which predictor model is used and what its error is.

## 1. Which predictor, and its error

**Model (proposed): constant-acceleration predictor.**
- Inputs at 8 kHz from the IMU: angular rate ω (gyro), and angular acceleration α taken as the least-squares slope of the last 32 gyro samples (4 ms window).
- Prediction to the moment sound reaches the ear: θ(t) = θ₀ + ω·t + ½·α·t², with t ≈ 1.3 ms (round 6).
- Because α is measured, the leftover error comes from jerk j and from how good the α estimate is, not from ½αt².

**Error terms at t = 1.3 ms** (assumptions: peak head acceleration ~6,000 °/s² reached in 15–30 ms, so peak jerk ~2–5 × 10⁵ °/s³; gyro noise 0.007 °/s/√Hz, a common phone-class MEMS figure):

| Term | Formula | Value |
|---|---|---|
| Jerk (pure model error) | ⅙·j·t³ | 0.00007–0.00018° |
| Lag of the α estimate (slope is centred 2 ms in the past) | j·(T/2)·t²/2 | ≈ 0.0008° at j = 5 × 10⁵ |
| Noise on α (σα ≈ 68 °/s² from a 32-sample slope) | ½·σα·t² | ≈ 0.00006° |
| Noise on ω (averaged) | σω·t | ≈ 0.0001° |
| **Total (worst case, terms added)** | | **< 0.001°** |

For comparison, a constant-velocity predictor leaves ½αt² ≈ 0.005° (round 6). The constant-acceleration model is about 5× tighter.

**Plain reading:** both are hundreds of times below the smallest angle people can hear (about 1° straight ahead). The constant-acceleration model is chosen because it costs almost nothing (one 32-tap slope per axis at 8 kHz ≈ 0.8 M MAC/s), and it keeps the error budget at the 0.001° level even for the fastest head turns. A window of 8 ms lowers noise further (σα ≈ 24 °/s²) but doubles the lag term, so 4 ms is the balance point.
**Fallback:** constant velocity (0.005°), if the α path is ever disabled.

## 2. K17. Ear Fit: the laptop measures your ears

**V1 basis (quoted):** "a non-individualized HRTF is the realism ceiling." "Photogrammetry personalization (a delta layer over the base set, first-party tier) is the mitigation, not a cure." The individualized HRTF slot exists in the first-party tier.

**What K17 adds (detail + improvement, same point):** an acoustic measurement that refines V1's photogrammetry delta. It keeps V1's 720-direction base set and its delta layer, and only makes the delta more accurate.

**How it works**
1. One-time, about 60 s: the user wears first-party in-ear buds and slowly turns their head in front of the laptop.
2. The laptop speakers play a quiet log sweep (about 70 dB SPL at the head). Each bud's outward-facing (feed-forward) mic sits at the ear-canal entrance and records what arrives.
3. Head orientation comes from the bud IMU (round 6 path). Head position relative to the speakers comes from the same camera/pose source K7 Sweet Spot Follow uses.
4. Each recording is a measured HRTF sample at a known direction. Continuous measurement while the head moves (as in Reijniers et al., below) gives hundreds of directions in one minute, mostly across the front and sides (about ±100° azimuth, ±30° elevation).
5. The HNPU fits the photogrammetry model to these samples. Directions that were not measured (behind, below) come from the fitted model, not raw data.
6. The result is stored as V1's delta layer. At profile load, Klangkerne rebuilds the full personalized 1.1 MB set once (on the K4 FFT engine). **Rendering cost after that is zero; added latency is zero.**

**Numbers**
- Delta size as spherical harmonics, order 10 (121 coefficients) × 32 bands × 2 ears × 16-bit ≈ 15 KB per person. Order 12 ≈ 21 KB.
- Sweep SNR: a 50 ms sweep over 20 kHz gives about 30 dB processing gain on top of a MEMS mic's ~65 dB SNR, more than needed.
- Measurement point: a mic at the blocked ear-canal entrance captures the directional information of the HRTF (Møller 1992, blocked-meatus method).

**Cost / risk (stated up front)**
- The bud body fills part of the concha and shifts its ~5 kHz resonance. That is why the measurement only corrects the photogrammetry model's fit and is never used raw.
- Behind-the-head directions are not measured, so front/back help comes from the improved model, not direct data.
- Needs first-party buds with a feed-forward mic, which is V1's first-party tier anyway.
- No new silicon: the sweep plays through Hallraum, the capture uses the K5 reference tap path, the fit runs once on the HNPU.

**Precedent:** Reijniers, Partoens, Steckel, Peremans, "HRTF Measurement by Means of Unsupervised Head Movements With Respect to a Single Fixed Speaker", IEEE Access 2020 (one fixed speaker plus free head motion). Blocked-meatus measurement: Møller, Applied Acoustics 1992.

**Must come true:** the bud mic's position must be stable across fits (±1 mm), and the camera pose must give head position to about ±2 cm at 0.5 m.

## 3. K18. Level-True Listening: Klangkerne knows the real loudness at your ear

**Basis:** Klangkerne already knows every step from sample to sound: the digital level, the exact drive volts (K10 S-Master Drive), the load (H1–H5 load sensing and impedance fingerprint) and, for first-party devices, the driver's signed sensitivity (V1's signed transducer profiles). Put together, it knows the sound level at the eardrum, not just a volume percentage.

**What it enables**
1. **True loudness compensation.** Human hearing loses bass and treble at low volume (equal-loudness contours, ISO 226:2023). Because Klangkerne knows the real level, it applies the exact correction for the level you are actually hearing, through the Beosonic EQ stage. This fits B&O's own "Loudness" tradition and V1's "fatigue-reduction DSP filters".
2. **Hardware sound-dose meter.** A-weighted energy at the eardrum, accumulated per week, following WHO–ITU H.870 (2022) safe listening (reference: 80 dB(A) for 40 h a week for adults, a lower budget in the sensitive mode). It runs in the always-on audio domain, so the count is exact even when the OS is asleep, and it reports to Alloy OS.
3. **Honest volume display:** the volume control can show dB SPL at the ear for first-party devices.

**Cost:** per channel 3 biquads (A-weighting) + square + accumulate; loudness compensation re-uses existing Beosonic biquads with level-driven coefficients. Estimate < 0.05 mW and a few hundred gates. No latency.

**Accuracy:** about ±1–2 dB for signed first-party profiles; third-party and unknown devices fall back to a conservative estimate and say so.

**Precedent:** ISO 226:2023 equal-loudness contours; Recommendation ITU-T H.870 (03/2022) "Guidelines for safe listening devices/systems"; EN 50332-3 dose-based warnings for personal music players.

**Must come true:** first-party signed profiles must carry sensitivity measured on a standard ear simulator (IEC 60318-4), and fit/seal must be detected (H2 impedance fingerprint helps) because a poor seal changes bass level by several dB.

## 4. Status
- §1 answers the coordinator's predictor question.
- K17 and K18 are new, Proposed, and stay inside V1's point (K17 sharpens V1's own delta layer; K18 uses data V1 and earlier rounds already hold).

**Family correction (round 17, Dec 18):** the Ear Fit model fit runs on the HNPU (Core 500, Ultra, Xeon), the LPNPU (Atom, Atom Ultra) or the Klang Cores (Core i500, which has no NPU). "Laptop speakers" means the device's own speakers (laptop or phone). Core 500 has no camera pipeline, so without a USB camera Ear Fit falls back to V1's photogrammetry delta. See round-17.md F5, F8, F9.
