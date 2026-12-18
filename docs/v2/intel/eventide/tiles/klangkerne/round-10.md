# Klangkerne V2 · Round 10 (Dec 17 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Status: everything here is **Proposed**. Nothing is kept until Francis decides. Figures are this thread's estimates for the coordinator's check.

## 1. Sonoral D4 "Deterministic Race" against the fixed-partition condition (round 8 §2c)

**Sonoral's answer (PR 579, D4):** in Tier-Invariant mode the IR swap lands exactly K partitions of 64 samples after the block-aligned commit. K is fixed when the scene is created, from the lowest tier's worst-case trace. **Updated (Sonoral, Dec 17 22:06 UTC; SoRT round 5 worst of five scenes, FIGURES.md and `tools/sonoral_model.py` R12b):** the lowest tier is now Atom, at 393k paths per block with T7 + T8 (32× per die). K = 1 up to about 197k paths (≈4.4 ms). K = 2 up to the Tier-Invariant maximum of 303k (0.77 × 393k, a 23% guard band; ≈5.7 ms). Without T8, Atom is 11× (135k): K = 1 to about 68k, maximum about 104k. (Earlier versions said Core 500 ≈200k / 400k, then Atom 221k / 340k. Both are superseded.) Free Race applies everywhere else.

**Confirmed: this meets the condition.** The swap index depends only on K and the block count, both identical on every tier, so the convolution switches IRs on the same sample everywhere.

Three details are needed on Klangkerne's side so the bits really match:
1. **K belongs to the scene record.** Klangkerne reads K from the same scene description that fixes the seed and budget. It never derives K from its own timing.
2. **Overrun must be deterministic too.** Sizing K from the lowest tier's (Atom's) worst case should make a late IR impossible. If one is ever late, the result must still be the same on every tier: Klangkerne keeps the previous IR and swaps at the next K boundary, and the event is logged to the CTS as a failure. It never swaps "when ready".
3. **The crossfade is fixed point.** The IR change is cross-faded over one 64-sample partition with fixed-point gains (a 64-step ramp, exact in Q1.15), so the fade itself is bit-exact.

**Same rule for K13 Tiefton Live:** a re-solved mode set swaps exactly K_T blocks after the geometry event, with K_T fixed at scene creation.

---

## 2. K22. Trickle Playback: audio for video and meetings at a few milliwatts

**Why.** Francis's headline for the platform, per Francis (relayed): even the strongest laptops get phone battery life when browsing, watching video or in meetings. The standard envelope is a dynamic 0.5–15 W curve heavily biased to 0.5 W (HWTD rule). Plain stereo playback is the audio load in exactly those cases.

**V1 basis.** V1 gives three states: full acoustic 412 mW, raw mode 31 mW, idle 1.8 mW ("Nothing addressed, nothing awake. 1.8 mW of leakage is the entire bill"). Raw mode is the full mixer/DSP path with SoRT never addressed. V1's state model stays as it is.

**What K22 adds.** A further state below raw mode, chosen by HWTD from what is actually addressed (HWTD gates everything; AFFINITY is only an instruction to it). When the only work is one or two stereo streams with no effects that need the mixer grid:
- one Klang Core runs, at a low clock (K1 per-core gating inside V1's mixer/DSP domain);
- the stream goes through K15 ASRC, Beosonic EQ, K18 and the Hallraum profile for the attached device;
- the other Klang Cores, K4, Tiefton and the FDN stay gated;
- SoRT is not addressed, as in V1 raw mode.

**Estimate, headphones (first-party, normal listening around 75 dB SPL)**

| Line | Figure |
|---|---|
| Leakage (V1 idle) | 1.8 mW |
| Digital processing: ASRC ~6 MMAC/s, EQ ~1, Hallraum 512-tap minimum phase ×2 ~49, K18 trivial ≈ 56 MMAC/s at 2 pJ/MAC | ≈0.11 mW |
| One Klang Core, control and clocking (estimate) | ≈0.3 mW |
| Analog: front-end bias at −20 dB volume (round 4: 0.16 mW) + S-Master modulator switching (estimate 0.5–1 mW) + drive into the headphone (µW at this level) | ≈0.7–1.2 mW |
| **Total** | **≈2.9–3.4 mW** |

*Superseded by round 11 (K23): Trickle on headphones ≈1.2–1.3 mW.*

That is about **0.6–0.7% of a 0.5 W platform budget**.

**Speakers (laptop, moderate level, about 65 dB SPL at 0.5 m):**
- Micro-speakers at about 82 dB/1 W/1 m need about 5 mW electrical per channel, about 12.5 mW for two channels at 80% amplifier efficiency (estimate).
- Add K6 Speaker Guard and K20 Phantom Bass (≈0.1 mW).
- **Total ≈ 16 mW, about 3% of 0.5 W.** The transducer dominates. Klangkerne's own share stays at about 3–4 mW.

**Meetings:** add 2–4 digital MEMS microphones (typically about 0.5 mW each) and PDM decimation (small). Echo cancellation runs on the GNA via the K5 reference tap, outside this tile. Klangkerne side: **≈+1–2 mW**.

**Entry and exit.** HWTD enters Trickle when the addressed work fits one core, and leaves it in under one block when a title addresses more (V1: "nothing wakes unless it is addressed").

**Must come true.**
- Per-core gating inside the mixer/DSP domain (K1).
- The S-Master modulator scales its switching rate down at low output (class-G rails and the round 4 volume-tracking bias are already proposed).
- Leakage stays at V1's 1.8 mW. It is now the largest line, so the 14A-E retention and leakage figures matter most.

**Precedent.** Phone audio subsystems play compressed audio from a low-power DSP island while the application processor sleeps (low-power audio offload on Android and iOS). Hearing aids run full DSP chains at around 1 mW.

---

## 3. Klangkerne side of multi-listener rendering (Sonoral Q7: 4 or 8 listener slots per die)

V1 already has "Multi-Zone Audio Routing: simultaneous output to speakers, headphones, and external interfaces with per-zone parameter control and DSP chains". This section only sizes the Klangkerne cost per extra listener, so Francis can answer Sonoral's Q7. It is not a new proposal.

| Per listener (64 sources, head-tracked) | Estimate |
|---|---|
| K4 convolution with HRTF folded in (round 3) | ≈1.8 mW |
| K16 HOA rotation | ≈0.3 mW |
| Stream profile, if head tracking is wired (round 8) | ≈0.4 mW |
| Hallraum for that listener's device | ≈0.1–0.2 mW digital, plus that device's analog drive |
| **Per listener** | **≈2.6 mW** |

- 4 listeners: ≈10 mW. 8 listeners: ≈21 mW. Both sit well inside V1's 412 mW full-acoustic figure.
- Capacity: K4 units and Klang Cores are repeatable units (K1), so HWTD adds units per listener. **Klangkerne does not limit Q7.** The choice rests on SoRT's 640 KB of IRA per extra 4 slots (Sonoral R7) and on Francis.

---

## 4. Roll-up of this round

| Item | Power | Area | Latency |
|---|---|---|---|
| D4 confirmation (three details) | 0 | 0 | 0 (swap at K, fixed) |
| K22 Trickle Playback | headphones ≈2.9–3.4 mW total; speakers ≈16 mW (transducer-dominated); meetings +1–2 mW | 0 (gating inside existing domains) | none added; exit in under one block |
| Multi-listener sizing | ≈2.6 mW per listener | units scale (K1) | — |

**V1 restored (Dec 18, V1 audit):** V1 ray budgets apply (Sonoral and every SKU page): Core 500 ×1 cluster, 6,144 ray-paths per 128-sample block, 64 sources; Atom, Atom Ultra, Core i500 and Core Ultra ×2, 12,288, 128; Xeon ×4, 24,576, 256. The earlier V2 path counts are withdrawn. V1's 8 octave bands apply everywhere ("8-octave-band payload per ray", "64 × 8 bands × 16-bit", ".ablx … eight 8-bit values", `ACX_BANDS_OCTAVE_8`); the 16-band adoption in round 18 is withdrawn.
