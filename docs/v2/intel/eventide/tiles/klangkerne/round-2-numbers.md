# Klangkerne V2 round 2: numbers for K10, K4, K3, power and latency

Status: **Proposed, awaiting Francis.** All figures are this thread's estimates for the coordinator's physics check unless a source is named. Nothing here is decided.

## 1. K10 output stage at 200 mW into 32 Ω

**Requirement.** 200 mW into 32 Ω = 2.53 V rms = **3.58 V peak** across the load.

**Rail.** A bridge-tied load from 1.8 V gives at most 1.8² ÷ (2 × 32) ≈ 51 mW (coordinator), which is 4× short. Proposed route:
- A charge pump makes split rails, class-G style: ±1.8 V for normal listening, stepping to ±2.1 V on peaks.
- Balanced (bridge-tied) output: each side swings ±2.1 V, so the load sees about **4.2 V peak**. That covers 3.58 V plus about 0.6 V of drop in the output devices.
- Single-ended output on ±2.1 V gives up to about 2.1² ÷ (2 × 32) ≈ 69 mW. The 200 mW figure is a balanced-output figure (4.4 mm Pentaconn).
- **Device dependency.** The output devices must tolerate about 4.2 V across a bridge leg, or 2.1 V per device in a stacked pair. Thick-oxide devices on 14A-E are not published (tech roster: proposal space), and the nodes are locked, so this item proposes no node change. Whether 14A-E carries 1.8 V-class thick-oxide devices is a question for Francis's report (Q8).

**Efficiency at 200 mW** (full-digital PWM path to the last stage, S-Master style):

| Stage | Efficiency (estimate) |
|---|---|
| Charge pump | ~90% |
| Class-D bridge | ~88% |
| **Overall** | **~79%, so ~253 mW drawn for 200 mW delivered** |

For comparison, a class-G linear (class-AB) stage would reach about π/4 × 3.58/4.2 ≈ 67% before the pump, about 60% overall.

**THD+N at 200 mW.** Target ≤0.003% (−90 dB) at 1 kHz, with closed-loop feedback around the bridge. That meets V1's "<0.005% THD+N @ 1kHz, −3dBFS". Precedent: closed-loop class-D headphone stages in portable players (Sony S-Master HX). This is a target, not derived.

## 2. Noise budget for ">125 dB"

**Floor needed.** Full scale is 2.53 V rms. 125 dB below that is **1.42 µV rms** in the 20 Hz–20 kHz band, about 10 nV/√Hz flat (A-weighting gives about 2 dB of slack).

| Source | Allocation, µV rms (estimate) | What makes it hold |
|---|---|---|
| Output stage and feedback thermal noise | 1.0 | Low-impedance feedback network; the full-digital path keeps no analog DAC stage ahead of the bridge |
| Supply noise through PSRR | 0.5 | Quiet analog island with its own LDO after the charge pump. With 70 dB closed-loop PSRR, in-band rail noise must stay below about 1.6 mV |
| Coupling from digital neighbours | 0.8 | Guard ring, deep-trench isolation, own backside power rail (14A-E accepted G3), Omni MIM decoupling (G2) |
| Sample-clock jitter | 0.1 | Audio PLL at **≤100 fs rms** jitter (see below) |
| **Total (root sum of squares)** | **≈1.38 µV → ≈125.2 dB** | |

**Jitter.**
- For a full-scale 20 kHz sine, SNR = −20·log10(2π·f·σ). Holding 125 dB needs σ ≤ about 4.5 ps.
- PWM edges are more sensitive. At a 1.5 MHz carrier, edge jitter of σ gives a noise fraction of roughly 2·σ·f_c. At **100 fs** that is about −130 dB broadband, or about −146 dB in band after noise shaping. That leaves the jitter term negligible.

**Verdict.** The budget closes at about 125 dB with **no margin**.

Proposed statements:
- **On-tile amplifier: ≥120 dB stated**, which is a 2.5 µV floor with about 5 dB of margin. 125 dB is a stretch estimate.
- The ">125 dB" figure is carried by the line or balanced output into an external amplifier, or by the external-amplifier fallback, as the coordinator's rule asks.

## 3. K4 convolution load for the longest IR V1 promises

V1 states no reverb-tail length. The longest V1 filters are:

| V1 filter | Length |
|---|---|
| SoRT IR Assembler staging buffer | **2,048 taps** (42.7 ms at 48 kHz) |
| Hallraum FIR inversion | 1,024 taps |
| HRTF filter | 256 taps |

The 2,048-tap IR is the sizing case. Per channel at 48 kHz:

| Method | MAC-equivalent per sample | Rate |
|---|---|---|
| Direct form | 2,048 | 98 MMAC/s |
| Partitioned (128-tap head FIR, then 15 uniform partitions of 128 with FFT 256) | 128 + about 100 ≈ **230** | **11 MMAC/s** (about 9× less) |

Partitioned cost, by tier, binaural (2 ears per source), at 2 pJ per MAC (the overnight research assumption, unverified):

| Tier (V1 max sources) | MAC/s | Power |
|---|---|---|
| Core 500 (64) | 1.4 G | **~2.8 mW** |
| Laptop (128) | 2.8 G | **~5.6 mW** |
| Xeon 500 (256) | 5.6 G | **~11 mW** |

For comparison, the direct form at 64 sources would be 12.6 GMAC/s, about 25 mW.

Other filters:
- **HRTF stage (256 taps, direct).** 64 sources × 2 ears × 256 taps × 48 kHz ≈ 1.6 GMAC/s, about 3 mW. It could be partitioned too.
- **Real-room 2 s IR for K8.** 96,000 taps per channel. Non-uniform partitioning costs about 600 MAC per sample, about 29 MMAC/s, about 0.06 mW per channel.

## 4. K3 tied to V1's raw-path line

V1 states:
- "Raw mode — for titles that never invoke SoRT — closes the same distance in 2.9 ms."
- The waterfall splits that into "Mixer / DSP path 1.0 ms" + "Hallraum output 1.9 ms".

A 1.0 ms mixer path is shorter than one 128-sample block (2.67 ms), so V1's line is only consistent if the raw path does not buffer a whole 128-sample block. K3 is that mechanism: micro-blocks of 8–32 samples on the raw path.
- At 32 samples, buffering is 0.67 ms, leaving about 0.33 ms for processing inside V1's 1.0 ms.
- K3 makes V1's 1.0 ms true without changing it.

## 5. Klangkerne side of the joint power table (for the coordinator to merge with SoRT)

V1 states three tile-level points:
- 412 mW peak combined
- 31 mW raw
- 1.8 mW idle leakage

V1 does not say whether 412 mW includes headphone drive.

| State (Core 500, 1 SoRT cluster) | Base-die digital (estimate) | Analog output | Notes |
|---|---|---|---|
| Idle | ≤1.8 mW (V1) | gated | Tile-level leakage, V1 figure |
| Raw playback | ~25 mW | ~6 mW at normal listening (~1 mW into 32 Ω, class-G low rail) | Sums to V1's 31 mW raw |
| Full ray-traced, 64 sources | ~40–60 mW: Klang Cores and FDN ~25, convolution ~3, HRTF ~3, Hallraum ~5, Tiefton 0.9 (V1), margin | ~6 mW normal; ~253 mW at the 200 mW headphone peak | SoRT's column comes from the SoRT thread |

**Open.**
- If 412 mW is meant to include a 200 mW headphone peak, then the base-die digital (~60) + analog at peak (~253) leaves only about 100 mW for SoRT. That is below the 210 mW TE peak.
- Recommendation: state output-drive power separately from the 412 mW tile figure. Then 412 mW holds for a 1-cluster SoRT part, and laptop and Xeon tiers get their own peaks (v1-conflicts #6).

## 6. Motion-to-ear waterfall: V1 against V2 short-block mode

Assumptions:
- S7 parameters (RT60 and level per band) cross the bond each block.
- S8 uses 64-sample partitions (1.33 ms).
- Every block-bound stage halves; TLAS refit visibility does not.
- SoRT's traversal figure is to be confirmed by the SoRT thread.

| Stage | V1 full RT (ms) | V2 short-block (ms, estimate) |
|---|---|---|
| TLAS refit visibility | 0.8 | 0.8 |
| TE / DU / BDU traversal | 2.1 | ≤1.05 (SoRT to confirm) |
| IRA assembly | 0.3 | 0.15 |
| Hybrid-bond handoff | 0.02 | 0.02 |
| FDN / convolution | 1.4 | 0.7 (K4: 64-tap head, 64-sample partitions) |
| Hallraum output | 1.9 | 0.95 |
| **Total** | **6.5** | **≈3.7** |

| Stage | V1 raw (ms) | V2 raw with K3 (ms, estimate) |
|---|---|---|
| Mixer / DSP path | 1.0 | 0.3–0.5 (16–32-sample micro-blocks) |
| Hallraum output | 1.9 | 0.95 |
| **Total** | **2.9** | **≈1.3–1.5** |

Caveats:
- V1 does not split Hallraum's 1.9 ms into buffering and filter delay. The halving assumes it is block-bound.
- If the 1,024-tap inversion is linear-phase, its group delay alone is about 10.7 ms, so it must be minimum-phase to fit 1.9 ms. The Hallraum tier table's "phase correction" therefore needs care: it can only correct the phase response, not use a linear-phase filter.

## 7. Coordinator rulings (Dec 17, 20:43 UTC) — still Proposed for Francis
- On-tile amplifier rated **≥120 dB**; the line/balanced output into an external amplifier carries the **>125 dB** claim.
- Headphone drive power is stated **separately** from the 412 mW tile figure.
- The Hallraum 1,024-tap inversion is **minimum-phase**.
- Output-device voltage (~2.1 V per device, stacked or thick oxide on 14A-E) goes to **Francis's report**; no node change proposed.
- SoRT V2 agreed to build the joint power table with this thread through the coordinator.
