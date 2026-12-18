# Klangkerne V2 control surface (Klangkerne side only, Proposed, Dec 17 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: **Proposed.** This lists which settings the V2 features expose, who may set them, and what HWTD keeps to itself. It extends V1's Sonica groups, using V1's names. It is not an API design and not a page plan. AcoustX (spatial scenes) belongs to the Sonoral/AcoustX thread. Only the Klangkerne parameters that AcoustX passes through are listed here.

**V1 Sonica groups (quoted names):** Device Enumeration · Spatial Renderer Control · DSP Parameter Injection · Low-Latency PCM Streams · Compressed Audio Support · Beosonic Parameter API · Hardware Attenuation Control ("0.1 dB granularity") · Multi-Zone Audio Routing.

**Three kinds of owner:**
- **User**: set in Alloy OS audio settings, behind the OS permission that already guards audio settings (zero-cost security). Titles can read these but not change them.
- **Title**: set by an application through Sonica or AcoustX.
- **HWTD**: never exposed as a setting. HWTD decides from what is addressed and from telemetry. Apps can read the state through device stats.

## 1. Per-listener and per-device (user)

| Control | Feature | Range / default | Sonica group |
|---|---|---|---|
| Personal HRTF on/off, Ear Fit session | K17 | off / on; one-minute fit | Device Enumeration (headphone modes) |
| Hearing profile on/off, run hearing test | K21 Media Assist | off by default; per ear | Beosonic Parameter API |
| Loudness compensation | K18 | on by default for first-party devices | Beosonic Parameter API |
| Weekly sound-dose display and limit mode | K18 (H.870 modes: standard / sensitive) | standard | Hardware Attenuation Control |
| Phantom Bass | K20 | on by default for speakers whose low cutoff is above content; never on headphones | Beosonic Parameter API |
| Output impedance: near zero or a chosen virtual value | H4 | near zero by default; virtual value per headphone profile | Device Enumeration |
| Hallraum profile: Studio (linear phase) or Low-latency | round 6 | per use; Studio for music with no head tracking | Device Enumeration |
| Room Fit measurement | K8 | run on request | Device Enumeration |
| Head-tracked speakers (Sweet Spot Follow) | K7 | on when the camera pose is permitted | Multi-Zone Audio Routing |

## 2. Per stream or scene (title)

| Control | Feature | Range / default | Sonica / AcoustX |
|---|---|---|---|
| Stream latency class: normal, low (micro-block), Stream (per sample) | K3, round 8 | normal | Low-Latency PCM Streams |
| Bit-perfect / native DSD request | K14 | off | Low-Latency PCM Streams |
| Tier-Invariant mode | Sonoral X11, Klangkerne round 8/10 | off; the scene record fixes K and K_T | AcoustX scene desc (passes to Klangkerne) |
| Head-tracked field (late HOA rotation) | K16 | on for listeners with pose | AcoustX listener desc |
| Object count limit for the codec bridge | K11 / Sonoral X18 | target's own limit | Spatial Renderer Control |
| Zero-latency monitoring of an input | K24 | off | Low-Latency PCM Streams |
| Capture channels and mic-array selection | K24, K5 | as enumerated | Device Enumeration |

## 3. HWTD only (state readable, never settable)

| Decision | Feature | Readable as |
|---|---|---|
| Which Klang Cores run, and which are cut | K1, K23 | active core count |
| Trickle / raw / full state | K22, K23 | power state |
| Retain or deep-cut instruction memory (break-even ≈0.08 s) | K23 | — |
| Tiefton bank size per zone (48 → 128/256) | K19 | resonator count |
| Pose source: Klangkerne's own fusion or the shared XR state | round 8 §4 | pose source |
| Class-G rail step, PWM carrier rate, front-end bias | K10, round 4, round 11 | — |
| Speaker Guard limits | K6 | limit active flag |
| Twin-PLL or pump-phase fence on real failure | round 13 | fault and ageing telemetry |
| Ageing self-calibration during idle | round 13 | last calibration results |

HWTD gates everything in §3. AFFINITY is only an instruction to HWTD (rule from Francis).

## 4. Readback for developers and the CTS (`acxDeviceGetStats` and Sonica stats)
- Pose-to-ear latency in use and pose source.
- Current SPL at the ear (K18) and the week's dose.
- Power state and the Klangkerne power estimate.
- Tier-Invariant checksum at the mix-output point (before Hallraum, K18 and H1–H5; round 8 §2c).

## 5. Must come true
- Alloy OS has a settings permission that covers the user rows. V1 already guards audio settings (zero-cost security).
- The hearing profile and audiogram stay under TME-MK and are never returned to titles (same rule as AcoustX X17 HRTF import).
