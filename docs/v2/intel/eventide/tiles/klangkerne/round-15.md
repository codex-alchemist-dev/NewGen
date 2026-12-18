# Klangkerne V2 · Round 15 (Dec 18 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: everything here is **Proposed**. Nothing is kept until Francis decides.
This round answers two review challenges relayed by the coordinator (Dec 18): a head turn to ear under 0.1 ms, and where the room-model data comes from.

---

## 1. Late Pose: head turn to ear under 0.1 ms

### 1a. Why round 8 stops at ≈0.36 ms
Round 8's Stream profile applies the pose at the **start** of the output chain (HOA rotation), so every later stage sits between the head and the ear: the pose stage (≈0.17 ms), the minimum-phase interpolator (≈0.10 ms) and the output samples. Making those stages faster cannot reach 0.1 ms, because the interpolator and the IMU alone use it up.

### 1b. The idea: apply the pose at the last point, not the first
Head-to-ear latency is the time from a head movement to the moment the sound's **direction** changes at the ear. The audio content may be delayed by the chain (that delay is the same for every direction, so the sound field doesn't swim). Only the pose has to arrive late, at the very end.

**Late Pose (proposed)** splits the head-tracked output into a base signal plus pose derivatives, and multiplies in the newest pose at the output rate:

1. The normal Stream chain renders the binaural signal **y₀** for the pose predicted at the moment those samples reach the ear (round 7 predictor, error <0.001° in steady motion).
2. In parallel it renders three **derivative signals** D_yaw, D_pitch, D_roll: the binaural signal's change per radian of head rotation. In the HOA domain these are cheap and exact. A yaw derivative only swaps each (l, m) channel with its (l, −m) partner scaled by m, and pitch and roll come from the same Ivanic–Ruedenberg recursion K16 already runs. Each derivative field then goes through the same zero-delay decode, Hallraum minimum-phase filter and interpolator as y₀.
3. At the **384 kHz** PWM rate, a 6-MAC **Late Pose stage** right before S-Master Drive computes, per ear:
   **y = y₀ + Δψ·D_yaw + Δθ·D_pitch + Δφ·D_roll**
   where Δ is the difference between the newest measured head pose and the pose that y₀ was rendered for.
4. The newest pose comes from a **fast gyro path**: the gyro sample is integrated onto the fused orientation in fixed function on every IMU sample. Accelerometer drift correction stays in the slow round 6 fusion (its 0.05 ms is no longer on the critical path).

### 1c. Waterfall (wired in-ear headphones on Klangkerne's own S-Master output)

| Stage | Round 8 Stream | Late Pose |
|---|---|---|
| IMU front-end filter (low-delay mode) | inside age | **≈0.010** (must come true) |
| IMU sample age | 0.0625 (8 kHz) | **≈0.016** average, 0.031 worst (32 kHz gyro) |
| Fusion | 0.05 | **≈0.001** (gyro integration, fixed function) |
| Transport, wired | 0.06 | **≈0.005** (64-bit frame at 12.5 Mb/s, sent the moment it is sampled) |
| HOA rotation, decode, Hallraum, interpolator | ≈0.14 | **off the pose path** (content delay only) |
| Late Pose stage + 384 kHz output tick | 0.021 | **≈0.003** |
| PWM + output filter | inside output | **≈0.005** |
| Driver + 1 cm to the eardrum | 0.03 | 0.03 |
| **Total head turn to ear** | **≈0.36 ms** | **≈0.07 ms** average, **≈0.09 ms** worst |

About 0.03 ms of the 0.07 ms is sound travelling through air inside the ear canal, which no chip can remove.

**Where it does not hold:**
- **Over-ear headphones:** the driver sits about 2.5–3 cm from the eardrum, so air alone adds ≈0.05 ms: **≈0.12 ms** total.
- **USB or Bluetooth headsets:** their own transport and DAC filter come after Klangkerne. A wireless bud could run the 6-MAC Late Pose stage itself if Klangkerne sends y₀ and the three derivatives (4× the stream). That is a must-come-true for the headset maker, not a Klangkerne claim.
- **Laptop speakers** follow the head by camera (Sweet Spot Follow), which is a different and slower path.

### 1d. Accuracy
- **Linearisation error.** Δ is the residual between the newest pose and the predicted pose. In steady motion it is the predictor error (<0.001°). On a sudden onset the predictor has no warning, so Δ can reach about 800 °/s × 0.44 ms ≈ 0.35°. The first-order error then scales as (l·Δ)²/2 at HOA order l = 7: (7 × 0.0061 rad)²/2 ≈ 9×10⁻⁴, **about −61 dB** below the signal, inaudible.
- **Hallraum and interpolator after the multiply.** Δ is applied after these filters, which is exact only if Δ is constant over the filter's response. The minimum-phase filters put almost all their energy in the first few samples, and Δ changes by under 0.01° in that time (estimate). Listening tests must confirm it.
- **Look-ahead option** (round 8, +0.17 ms) still only affects content delay, so it no longer costs head-to-ear time.

### 1e. Cost
- Three extra copies of decode + Hallraum + interpolator: about 3 × (2,048 + ~1,500 tail + 1,024 + 512) ≈ **15,000 MACs per sample** ≈ 730 MMAC/s ≈ **≈1.5 mW** at 2 pJ/MAC (14A-E), only while head tracking is active.
- HWTD can drop to **yaw only** (≈0.5 mW) when telemetry shows pitch and roll rates are low. Yaw is where fast head turns happen.
- Late Pose stage: 6 MACs × 2 ears × 384 kHz ≈ 2.3 MMAC/s, negligible.
- Area: about 3× the round 8 Stream Lane, estimate **<0.06 mm²** on 14A-E. Head-tracked playback total moves from ≈0.41 mW to **≈1.9 mW**; Trickle playback (no head tracking) is unchanged.

### 1f. Must come true
- The headset IMU runs its gyro at **32 kHz** with a low-delay front-end filter (≤10 µs group delay). Shipping 6-axis IMUs such as TDK's ICM-42688-P list a 32 kHz output data rate; the filter group delay at that rate must be confirmed per part.
- The IMU link sends each gyro sample as soon as it is taken (no FIFO batching), as round 8 condition 3 already requires.
- Listening tests confirm that applying Δ after the Hallraum and interpolator filters is inaudible.

**Precedent:** late latching and timewarp in VR rendering (the newest head pose is applied at the last stage before scan-out); closed-form HOA rotation derivatives (Ivanic & Ruedenberg 1996, already used by K16); sample-rate gyro integration in camera optical image stabilisation.

**What V1 already had:** V1 head tracking and the HRTF set. Late Pose only moves where the pose is applied. It does not change V1's binaural pipeline or the tile's point.

---

## 2. Where the room-model data comes from

Klangkerne never invents a room. Every room model it uses has one of five sources:

| # | Room data | Source | When it is made | Owner | V1 or V2 |
|---|---|---|---|---|---|
| 1 | **Game room geometry + materials (.ablx)** | The title's own scene, tagged with V1's 48 material presets (per-band absorption, scattering, diffraction-edge flag) | Authored with the game | Developer, SoRT format | V1 |
| 2 | **Low modes per reverb zone (Tiefton LUT)** | V1's "offline FEM solve … per reverb zone" on the .ablx geometry: up to 48 modes, 288 B per zone, ~4 s bake per zone | Bake time | Developer's tools | V1 |
| 3 | **Live geometry changes** (door opens, wall breaks) | K13 Tiefton Live re-solves the zone's discrete modes from the changed .ablx proxy, triggered by the game's or SoRT's geometry-change event | Runtime, on events | Klangkerne | V2 proposed |
| 4 | **Late-tail decay per band** (RT60 + level, 8 bands) | SoRT's live traces through the .ablx scene (S7, every 2.67 ms per listener and zone). Far zones: the RT60 prior in Sonoral's 40 B Horizon record, from the bake. K19 cluster resonators take their decay from S7 too | Runtime | SoRT | V2 proposed (joint) |
| 5 | **The real room the user sits in** | K8 Room Fit: the machine plays a ~1 s sweep on its own speakers, records it on its own microphones, and fits the low modes and per-band absorption by least squares. Speaker and mic responses come from per-chassis factory calibration (same as K6) | On user request (OS setting) | Klangkerne | V2 proposed |

**The listener** is separate from the room: V1's 720-direction HRTF set plus V1's photogrammetry delta, refined acoustically by K17 Ear Fit (round 7).

**Rules that follow from this:**
- Game audio uses sources 1–4 only. The real room (source 5) is used for speaker EQ and real-room bass, never mixed into a game's virtual room.
- With no .ablx (non-AcoustX titles, music, video), there is no virtual room: Hallraum and Tiefton correct only the output device and, if the user ran Room Fit, the real room.
- Room Fit measurement data stays on the device and is treated like other sensor data (zero-cost security rule: it lives in the same protected memory as V1's HRTF delta).
- K8's candidate-room traces on SoRT run only when no AcoustX title holds SoRT (round 1 fix).

**Must come true:** bake tools export RT60 per zone (round 8); games or SoRT report geometry-change events (K13); per-chassis mic and speaker calibration ships from the factory (K8).
