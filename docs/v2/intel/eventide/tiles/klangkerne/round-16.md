# Klangkerne V2 · Round 16 (Dec 18 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: everything here is **Proposed**. Nothing is kept until Francis decides. Figures are estimates unless a source is named.
This round answers three review challenges relayed by the coordinator (Dec 18): Bluetooth earbuds, the 135.6 dB figure in the deck, and the headset-side power of a 32 kHz IMU.

---

## 1. Bluetooth earbuds

### 1a. Without Late Pose in the bud
The head pose goes up the radio link to the laptop, and the rendered audio comes back down it. Both legs sit inside the head-to-ear time:

| Stage | Estimate |
|---|---|
| Pose uplink (LE Audio isochronous interval 7.5–10 ms, plus sample age) | ≈5–10 ms |
| Render on Klangkerne (Stream profile) | ≈0.3 ms |
| Audio downlink (LC3 frame, isochronous interval, bud buffer, bud DAC) | ≈15–25 ms |
| **Head turn to ear, physical** | **≈20–35 ms** (LE Audio). Classic Bluetooth (SBC/AAC) is ≈100–200 ms. |

The round 7 predictor covers the horizon, but its error grows roughly with the square of the horizon. Round 6 gave ≈0.1° at 4–6 ms for Wi-Fi headsets. At ≈30 ms that becomes about **2–4° on a sudden turn** (estimate), with ≈1° typical. That is noticeable, so a wireless bud needs Late Pose in the bud.

### 1b. Late Pose in the bud: yes, with a 32 kHz IMU there
Head-tracking buds already carry an IMU, so the bud can run the 6-MAC Late Pose stage itself:

1. Klangkerne renders, per ear, **y₀** for the pose predicted at the bud's presentation time. Alongside it go the three derivative signals (yaw, pitch, roll) and **one second-order yaw term** (see 1c). With each LC3 frame it also sends the predicted pose that y₀ was rendered for: 16 B, stamped on LE Audio's shared isochronous timebase.
2. Each bud integrates **its own** gyro at 32 kHz onto the fused orientation. Using each bud's own IMU avoids a bud-to-bud relay hop.
3. At its DAC modulator rate, the bud computes y = y₀ + Δ·D (+ ½Δ²_yaw·D₂), where Δ is its newest pose minus the pose sent with the frame.

| Stage (in the bud) | Estimate |
|---|---|
| IMU front-end filter + 32 kHz sample age (avg) | ≈0.026 ms |
| Gyro integration on the bud DSP | ≈0.002 ms |
| Late Pose stage at the modulator rate + DAC output | ≈0.008 ms |
| Driver + about 1 cm of air | ≈0.03 ms |
| **Head turn to ear** | **≈0.07 ms**, the same as wired in-ear |

**Condition:** the bud's codec must apply the stage **after** its own interpolator. If it only accepts 48 kHz PCM before the interpolator, that filter's delay is added: about **0.2–0.4 ms** with a low-latency interpolator. That is still about 100× better than 1a. This is a must-come-true for the bud chip maker, not a Klangkerne claim.

### 1c. Accuracy over the radio
Δ is now the radio-horizon prediction error, up to about 2–4°, not the ≈0.35° of the wired case.
- **First order alone:** the error is (l·Δ)²/2 at HOA order l = 7. At 1°: about **−42 dB**. At 4°: about −18 dB, which is too high.
- **With the second-order yaw term:** the residual is (l·Δ)³/6. At 4°: about **−34 dB**. At 2°: about **−52 dB**. These errors last only until the predictor catches up, within one radio interval. Yaw carries the fast turns, so only yaw gets the second-order term.
- **Δ clamp:** if Δ exceeds 6° (a lost frame or a jolt), the bud holds the last good correction and fades back, and HWTD logs the event.

### 1d. Bandwidth and power
- **Streams per bud:** y₀ at LC3 ≈124 kbps, plus four correction streams. These are multiplied by Δ ≤0.07 rad, so their coding noise is pushed down by ≥23 dB, and they can be coded at ≈32 kbps each. Total ≈250 kbps per bud, about double today's stream. It fits the LE 2M PHY.
- **Bud power added for Late Pose, over a head-tracking bud at 8 kHz** (estimates): radio airtime ≈+0.3–0.6 mW; decoding four low-rate LC3 streams ≈0.1–0.2 mW; the Late Pose stage ≈0.02 mW (5 MACs × 384 kHz at ~10 pJ/MAC); 32 kHz IMU readout ≈+0.1–0.2 mW (§3). **About +0.5–1 mW per bud.**
- **Klangkerne side:** the wired Late Pose render (≈1.5 mW) plus about 0.3 mW to encode the extra LC3 streams on the Klang Cores. HWTD drops to the plain stream (1a) when the bud reports no Late Pose support.

**Must come true:** the bud codec applies the stage after its interpolator (or the 0.2–0.4 ms figure applies); the bud and Klangkerne share LE Audio's isochronous timebase for pose stamps; the bud firmware carries the 6-MAC stage and the four extra LC3 decodes.
**Precedent:** LE Audio isochronous channels with a shared presentation delay; head-tracked spatial audio on shipping buds (pose sensed in the bud); late latching in VR.

---

## 2. The 135.6 dB figure in the deck
The docs state **≥130 dB as the headline** and **≈135.6 dB as the design point**, so the headline carries about 5 dB of margin (round 3). The deck's analog slide showed the 135.6 dB bar but not its basis or its levers. A new slide now does: basis 2.53 V rms into 32 Ω (V1's 200 mW point), unweighted, 20 Hz–20 kHz, and the round 3 noise budget term by term.

| Term | µV | On-tile lever (round 3) |
|---|---|---|
| Output stage | 0.30 | four interleaved class-D loops per channel on a 3-level flying-capacitor bridge; ≈250 Ω feedback |
| Digital coupling | 0.20 | analog island outside the SoRT footprint; deep-trench ring, own supply bump, Klang Core clocks locked to the PWM carrier |
| Supply and reference | 0.20 | cascaded LDOs after the class-G pump; reference RC filter on Omni MIM |
| Jitter | 0.05 | audio PLL ≤50 fs rms |
| **Root sum of squares** | **≈0.42** | **≈135.6 dB** (2.53 V rms full scale) |

---

## 3. Headset-side power of a 32 kHz IMU
- **Sensor:** TDK's ICM-42688-P datasheet gives **0.88 mA** in 6-axis low-noise mode, at 1.71–3.6 V. At 1.8 V that is **≈1.6 mW**. Gyro-only is lower: about 1.1 mW (estimate, not in the datasheet summary). Low-noise current is set mostly by the sensing front end, not by the output data rate, so 8 kHz and 32 kHz cost about the same in the sensor.
- **Readout at 32 kHz:** 64-bit frames are ≈2 Mb/s on I3C or SPI, plus waking the bud or headset DSP for every sample. That is about **+0.1–0.2 mW** over 8 kHz (estimate).
- **Total in the headset: ≈1.7–1.9 mW** for 6-axis, about 1.2–1.3 mW gyro-only. Of that, only ≈0.1–0.2 mW is the cost of going from 8 kHz to 32 kHz.
- **Scale:** earbuds play at roughly 10–20 mW each (typical figures, estimate), so an always-on 6-axis IMU is a sizeable share. Klangkerne's HWTD-side policy is to ask for 32 kHz only while a head-tracked field is playing. Otherwise the headset falls back to its own low-power motion mode. The headset maker owns that switch.
