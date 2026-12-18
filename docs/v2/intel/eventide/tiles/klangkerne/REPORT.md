# Klangkerne V2 · Complete V2 report, family-audited (Dec 18 2026)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).

**V1 baseline:** every V1 technology (28 rows: Beosonic, B&O Spatial Audio Engine and Acoustic Tuning, Sonica, Hallraum tiers, HRTF set, codec bridge, Atmos/DTS:X, codec list, analog, latency, V1 ray budgets and 8 octave bands, .ablx, GNA, Klangkerne Protocol QoS), the Ford × B&O × Intel lineage and the B&O wH105 headphone (BangOlufsen/wH105/, which carries Klangkerne on 04A + 06E) are written in [V1-TECHNOLOGIES.md](V1-TECHNOLOGIES.md). V1 stands wherever this report differs.


**Status: every item in this report is Proposed.** Francis decides. Nothing in it is Kept. Where an open question is not a node decision, this report takes the best default, marks it **Proposed (default taken)**, and moves on. Those defaults, plus the items that are Francis's alone, are listed in §10 for the morning list.

This report replaces the one Francis rejected on Dec 18 ([REPORT-rejected-2026-12-18.md](REPORT-rejected-2026-12-18.md)): every family assumption is now checked against the V1 SKU model and pages (round 17, §3b). It gathers rounds 1–17, the joint power table, the control surface and the self-audit into one document. Each section names the round file that holds the reasoning, the precedent, the cost and what must come true. Figures are estimates unless marked measured. It is documentation of the tile's technology. It is not a page plan.

---

## 1. What V2 adds

V1's tile wording is quoted in [v1-framing.md](v1-framing.md) for reference only. This report proposes no headline or tagline wording; the V2 headlines are not settled here. The figures below are technical figures, all Proposed.

**V2 in figures (all Proposed):**
- **≥130 dB** dynamic range (unweighted, ≈132 dB(A)) from the tile's own analog output, at every volume step, from −55 °C to 125 °C. Design point ≈135.6 dB. **140 dB** from −10 dB volume down. V1: "125 dB".
- **≤−120 dB THD+N** at 1 kHz. V1: "<0.005% THD+N @ 1kHz, −3dBFS".
- Head turn to ear **≈0.07 ms** wired in-ear with Late Pose (round 15; ≈0.09 ms worst, ≈0.12 ms over-ear), ≈0.36 ms with the round 8 Stream profile alone. After prediction it is ≈0 perceived (error <0.001°). V1 raw path: 2.9 ms.
- Video, music and meetings on headphones at **≈1.2–1.3 mW** for the whole tile, on every family, Atom phones included (the PCM read from LPDDR6X is ≈0.01 mW). Idle **≈0.2 mW**. V1: raw "31 mW", idle "1.8 mW".
- The full V1 reference scene, ray traced, at **≈41–47 mW** for the whole tile on Core 500 (SoRT 4.6 mW). V1 states SoRT alone at "118 mW".
- V1's peak of **412 mW** is held: HWTD caps the sum of Klangkerne and SoRT when both peak together.

---

## 2. Rules followed (inherited.md)
- Follow V1, add detail, improve, never change the point of a tile (per Francis, relayed). Read V1 and the surrounding V1 first (§0 of v1-framing.md lists the pages).
- HWTD gates everything. AFFINITY (the envelope) is only an instruction to HWTD. HWTD's per-unit independent scheduling is V1 behaviour since day 1 and is not presented as new.
- Scalability through cores. Zero-cost security only. 30-year life with no performance or area cost (FRANCIS-DECISIONS.md). Nodes 04A, 06E, 14A-E and FOveros 2.0 are locked.

---

## 3. Architecture

| V1 domain | V2 content (Proposed) | Rounds |
|---|---|---|
| **D1 mixer/DSP** | **K1 Klang Cores**: 8 identical audio DSP cores (wide SIMD, 24/32-bit fixed point + FP32) on every SKU, each with its own memory, power switch and clock. HWTD places jobs (K2, earliest-deadline-first). Fixed-function units beside them: **K4** partitioned convolution, **K15** ASRC, Tiefton/**K19** resonator bank, FDN | 1, 3, 8 |
| **D2 TE+DU, D3 BDU+IRA** | SoRT (own thread). Klangkerne receives IRs, S7 decay envelopes, Horizon records | — |
| **D4 Hallraum** | Hallraum profiles (Studio linear phase; low-latency minimum phase), the **Stream Lane** (a per-sample fixed-function path), **K10 S-Master Drive** analog output, **H1–H5** headphone sensing, **K24** capture inputs, **K12** audio clock | 2–4, 6, 8, 12 |

- **K23 core-grain power-cut:** V1's True Tile Power-Cut applied inside the tile, per Klang Core and per memory block. HWTD cuts what is not addressed. Instruction memory is retained by default as a design choice: +0.03 mW, and it keeps a 2–5 µs wake. HWTD may also cut it after the break-even: ≈0.08 s on ZAM, ≈0.2–0.3 s on Atom, ≈0.6–0.8 s on Core i500 (rounds 11, 17).
- **Area over V1's 18 mm²** (estimates): analog 130 dB route and headphone side ≈+0.7–1.25 mm² (140 dB rung ≈+1.5–2.35); capture ≈0.15–0.25 mm²; Stream Lane <0.02 mm²; twin PLL <0.01 mm². The rest re-uses existing blocks.

### 3b. Per-family facts Klangkerne depends on (V1 SKU model and pages; round 17)
| Family | Main memory | Kache (bLLC) | NPUs | Camera | SoRT clusters | Klangkerne consequences |
|---|---|---|---|---|---|---|
| Core 500 | ZAM | yes | HNPU + LPNPU | **no** | 1 | K7 and K17 need a USB camera, else they fall back (fixed sweet spot; V1 photogrammetry delta) |
| Core i500 | **DDR6, no ZAM** | yes | **none** | yes | 2 | fits run on Klang Cores; no predicted wake; Horizon lines in Kache; deep-cut break-even ≈0.6–0.8 s |
| Core Ultra 500 | ZAM + DDR6 | yes | HNPU + LPNPU | yes | 2 | as written |
| Core Xeon 500 | ZAM + DDR6 | yes | HNPU + LPNPU | yes | 4 | as written |
| Atom / Atom Ultra 500 | **LPDDR6X only, no ZAM** | **none** | LPNPU only | yes | 2 | profiles, IR partitions, .ablx reads and Horizon lines use LPDDR6X (first ≈8 Horizon zones in Klang Core memory); Ear Fit on the LPNPU; break-even ≈0.2–0.3 s |

V1's "loaded from ZAM in under 0.2 ms" holds in time on every family (1.1 MB at ≥50 GB/s is ≤0.03 ms); only the memory named differs (V1 conflict #18, widened). .ablx "lives in shared bLLC" cannot hold on Atom (new V1 conflict #20); per the SoRT thread it lives in LPDDR6X there, with the 15-zone neighbourhood in SoRT's S5.

---

## 4. Technologies by area

### 4a. Mixing, convolution and formats
| ID | What | Key figures | Round |
|---|---|---|---|
| K1 | Klang Cores | 8 per SKU, HWTD-placed jobs | 1 |
| K2 | Deadline scheduling | EDF inside HWTD (detail of V1) | 1 |
| K3 | Micro-block raw path | matches V1's "Mixer / DSP path 1.0 ms" | 1, 2 |
| K4 | Zero-delay partitioned convolution, HRTF folded into the IR, frequency-domain mix | ≈1.8 mW at 64 sources; changed-partition flag from SoRT | 1, 3 |
| K11 | Atmos/DTS:X at full object counts | codec bridge clusters to each target's limit (with Sonoral X18) | 1 |
| K14 | Native DSD, bit-perfect 384 kHz | direct to S-Master Drive | 3 |
| K15 | Hardware ASRC, also applies SoRT's Doppler | ≤−150 dB; ≈0.8 mW at 64 streams; Q32.32 fixed point | 3, 8 |

### 4b. Spatial and head tracking
| ID | What | Key figures | Round |
|---|---|---|---|
| K16 | Late 7th-order HOA rotation (Sonoral "Acoustic Timewarp") | ≈0.3 mW | 5 |
| — | 8 kHz IMU, prediction to the time sound reaches the ear | constant-acceleration predictor, error <0.001° at 1.3 ms | 6, 7 |
| — | Stream profile (per-sample head-tracked path) | wired head turn ≈0.36 ms (≈0.53 ms with 8-tap look-ahead); ≈0.41 mW while tracking | 8 |
| — | Late Pose (pose applied at the 384 kHz output via yaw/pitch/roll derivative signals, 32 kHz gyro) | head turn to ear ≈0.07 ms in-ear (≈0.09 worst), ≈1.5 mW extra while tracking (≈0.5 mW yaw only) | 15 |
| — | Shared pose with a Vision/XR tile (pitch P3) | publish predictor state, 48 B at 8 kHz; hop ≤10 ns (TD round 3); Klangkerne's own fusion stays for audio-only | 8 §4 |
| K7 | Sweet Spot Follow: head-tracked crosstalk cancellation on speakers | camera pose 8–17 ms old; ≤ about 1° with prediction; Core 500 has no camera pipeline (USB camera or fixed sweet spot) | 1, 6, 17 |
| K17 | Ear Fit: the device's speakers + bud mics refine V1's photogrammetry HRTF delta | ≈15 KB per person; 0 rendering cost; fit on HNPU, LPNPU (Atom) or Klang Cores (Core i500) | 7, 17 |

Wi-Fi headsets: ≈4–6 ms physical, ≈0.1° error after prediction (round 6).

### 4c. Room, bass and reverb
Room data has five sources (round 15 §2): the title's .ablx scene, V1's FEM bake per zone, K13 live re-solve on geometry events, SoRT's live S7 decay (and the Horizon RT60 prior), and K8's measurement of the real room. Game audio never uses the real-room fit.

| ID | What | Key figures | Round |
|---|---|---|---|
| Tiefton (V1) + K19 Deep Bank | V1's 48 modes kept as the discrete part below the Schroeder frequency, plus cluster resonators to 220–300 Hz | 128 resonators cover any room size at T60 ≤0.8 s; 256 for live halls; ≈0.11 mW at 3 kHz multirate | 8 |
| K13 | Tiefton Live: event-driven modal re-solve | swaps at fixed block boundaries | 1, 8 |
| K8 | Room Fit: measured real-room modes | Klangkerne owns it (agreed with SoRT); fit on a Klang Core on every family | 1, 17 |
| K20 | Phantom Bass for small speakers | modal harmonic resonators with no IMD; ≈0.02–0.05 mW | 9 |
| S7 tail | FDN late tail from SoRT's per-band RT60 and level | 32 B per listener-zone per block | open-questions |
| Horizon Tail | far-zone tails beyond the resident set (Sonoral round 12) | shared 300 ms per-zone delay lines in the family's memory (ZAM; Kache on Core i500; Klang Core memory for ≈8 zones then LPDDR6X on Atom), RT60-clustered FDN banks; ≈1–2 mW typical, ≤3.5 mW at 64 × 4 (≈3.9–4.1 mW on Atom) | 14, 17 |

### 4d. Output and listening
| ID | What | Key figures | Round |
|---|---|---|---|
| K10 | S-Master Drive: full-digital PWM output, class-G charge pump (±1.8/±2.1 V plus a ±0.6 V low step), balanced BTL, capacitive feedback, front-end bias that tracks volume² | 200 mW @ 32 Ω balanced; 130 dB costs ≈16 mW stereo at full volume, ≈0.16 mW at −20 dB | 1–4, 11 |
| H1–H5 | Load sensing, impedance fingerprint, adaptive drive (8–600 Ω), output impedance <0.1 Ω or a chosen virtual value, load-aware Hallraum | — | 4 |
| — | Output specs | THD+N ≤−120 dB @1 kHz, ≤−105 dB @20 kHz; crosstalk ≤−130 dB balanced, ≤−110 dB single-ended | 5 |
| — | Hallraum profiles | Studio = V1's linear-phase "phase correction"; low-latency = minimum phase, 512 taps, ≤0.2 ms excess-phase residual | 6 |
| K6 | Speaker Guard | excursion and thermal protection | 1 |
| K18 | Level-True Listening | true SPL at the eardrum ±1–2 dB; ISO 226:2023 loudness compensation; H.870 dose meter | 7 |
| K21 | Hearing Fit: calibrated hearing test + Media Assist | ≈0.02 mW; hearing-aid mode parked (§10) | 9 |

### 4e. Capture and clock
| ID | What | Key figures | Round |
|---|---|---|---|
| K24 | Capture path | 8 digital mics; headset ADC ≥100 dB(A); line-in ≥120 dB(A), 125 stretch; monitoring round trip ≈0.25 ms | 12 |
| K5 | Echo reference tap | sample-aligned reference to the GNA echo canceller | 1 |
| K12 | Audio clock master | inputs and outputs on one clock, so AEC never tracks drift | 1, 12 |

### 4f. Determinism (AcoustX Tier-Invariant mode)
- K15 runs in fixed point. The ratio is 1 − Δdelay/(64×128), an exact shift, with a Q32.32 phase at ≈−184 dB.
- The frequency-domain sum runs in source-ID order on one core: ≈+0.01 mW, no block latency.
- IR swaps: V1 ray budgets apply (Sonoral and every SKU page): Core 500 ×1 cluster, 6,144 ray-paths per 128-sample block, 64 sources; Atom, Atom Ultra, Core i500 and Core Ultra ×2, 12,288, 128; Xeon ×4, 24,576, 256. The earlier V2 path counts are withdrawn. V1 bands apply: "8-octave-band payload per ray"; Material LUT "64 × 8 bands × 16-bit = 8 KB".
- The determinism point is the mix output, before Hallraum, K18 and H1–H5 (rounds 8, 10).

---

## 5. Power (joint-power-table.md; SoRT rows confirmed by Sonoral)

| State | Whole tile (Core 500, one SoRT die) | V1 |
|---|---|---|
| Idle | ≈0.2 mW | 1.8 mW |
| Trickle playback, headphones (K22 + K23) | ≈1.2–1.3 mW | — |
| Trickle, laptop speakers | ≈16 mW (transducer-dominated; Klangkerne share ≈1.5 mW) | — |
| Meetings | +≈1–2 mW (mics, decimation) | — |
| Raw mode (game mix without SoRT) | ≈7–14 mW | 31 mW |
| Full V1 reference scene (Core 500; on Atom SoRT is ≈4.1 mW per the SoRT thread's round 9) | ≈41–47 mW with T7 (≈43–49 without); ≈48–54 with S7 late paths | SoRT "118 mW" |
| Peak | held at 412 mW by an HWTD cap on the coincident sum (SoRT die peak 346) | 412 mW |
| Each extra listener | ≈+2.6 mW on Klangkerne | — |

Headphone drive power is outside these totals, as in V1 (≈280 mW drawn at the 200 mW peak). Wake from Trickle to raw takes ≈2–5 µs, and to full spatial <0.2 ms, with no gap in the sound (round 11).

---

## 6. Latency

| Path | V1 | V2 (Proposed) |
|---|---|---|
| Full ray-traced motion to ear (default block) | 6.5 ms (tile) / 6.4 ms (Sonoral) | unchanged default. Opt-in short block and Race are Sonoral's (FIGURES.md) |
| Raw path | 2.9 ms | ≈1.3–1.5 ms with micro-blocks |
| Head turn to ear, wired | — | ≈0.07 ms in-ear with Late Pose (≈0.36 ms Stream profile alone) |
| Head turn to ear, Wi-Fi headset | — | ≈4–6 ms, ≈0.1° after prediction |
| Head turn to ear, Bluetooth LE Audio buds | — | ≈20–35 ms without Late Pose in the bud; ≈0.07 ms with Late Pose in the bud (≈0.2–0.4 ms if the bud codec applies it before its interpolator) (round 16) |
| Monitoring round trip (input to headphone) | — | ≈0.25 ms |

---

## 7. Reliability and temperature (round 13; decided rules applied)
- The stated ≥130 dB holds from −55 °C to 125 °C (design point 137.0 dB down to 134.3 dB). No derating.
- Twin audio PLL and N+1 class-G pump phases, both fenced only on real failure. ECC and scrub on coefficient memory; parity only on delay lines. DICE latches at pump and PLL control.
- Output electromigration is sized for 79 mA rms / 112 mA peak at 105 °C over 30 years (2 bumps per output pin).
- An idle DAC→ADC self-calibration feeds HWTD ageing telemetry.
- Planning share of 14A-E's 0.8 FIT: ≤0.1 FIT (accepted by the coordinator as a planning figure).

---

## 8. Control surface (control-surface.md)
- **User** (OS settings): Ear Fit, loudness, dose limits, Phantom Bass, Hearing Fit, output impedance, Hallraum profile, Room Fit, Sweet Spot Follow.
- **Title:** latency class, bit-perfect/DSD, Tier-Invariant, head-tracked field, object cap, monitoring and capture.
- **HWTD only** (readable, never settable): cores and cuts, power state, memory retention, Tiefton bank size, pose source, rails/carrier/bias, Speaker Guard, fences, ageing calibration.
- Hearing profiles and HRTFs are never returned to titles; they stay under TME-MK.

---

## 9. V1 conflicts (v1-conflicts.md, #1–20)
Twenty are logged, each with a recommendation. The ones that matter most:
- **#13** analog output on 14A-E (200 mW, >125 dB): needs K10's route.
- **#6** 412 mW against 2 × 210 mW TE: held by the HWTD cap.
- **#12** raw 1.0 ms mixer path against the 2.67 ms block: K3.
- **#19** Tiefton's 48 modes against the 140–220 Hz blend: K19.
- **#18/#20** "from ZAM" and "lives in shared bLLC" on families without ZAM (Core i500, Atom) or without bLLC (Atom).
- Naming: Smart Sound/HDA "Yes" rows (#2), Sonica against "Intel × B&O Sound API", GNA location (#4).

---

## 10. Defaults taken, and the morning list

**Defaults taken (not node decisions, so work went ahead; all Proposed and reversible):**
| Question | Default taken |
|---|---|
| Q2 SoRT/Klangkerne boundary | V1's split; Wave Lane and Room Fit are joint items |
| Q3 GNA location | own tile (generator), with K5's direct reference path |
| Q4 Tiefton wording | the tile page's "modal correction" |
| Q5 "Smart Sound: Yes", "HDA: Yes" | compatibility interfaces Klangkerne presents to the OS, not blocks in the path |
| Q6 names | Sonica and Alloy OS (tile page names) |
| Q8 analog route | K10 as the route, with an external-amplifier fallback stated |
| Q10 node for the DSP | stays on 14A-E (approved assignment) |
| Q11 latency figure | 6.5 ms (waterfall sum), with the raw path's block size stated |
| K9 haptics | **parked**: it would shift the tile's point |
| K21 hearing-aid mode | **parked**: it is a medical device; Media Assist stays proposed |
| Stream Lane | proposed, as detail inside V1's Hallraum domain |

**For Francis only (node or naming calls, or a change of point):**
1. **Q1** bond naming: V1 tile text writes "Foveros 2.0 hybrid bond · ASSI 2.0 0.4 µm"; the hub writes "FOveros 2.0". His naming call. Not a typo claim.
2. **Q7** whether the micro-step electrical features apply to 14A-E (nodes locked; nothing proposed).
3. **Q12** hardware mic-mute switch and indicator (costs area; zero-cost security rule).
4. Whether to un-park K9 haptics or K21 hearing-aid mode.
5. Any change to V1's 412 mW peak (only if the HWTD cap is not wanted).

---

## 11. Must come true (across the report)
- 14A-E gets thick-oxide, 1.8 V-tolerant devices and precision analog for K10/K24. These are unpublished; v1-conflicts #13.
- Package bumps carry 112 mA peak per output pin at 105 °C over 30 years.
- Headsets stream an 8 kHz gyro on an isochronous link (32 kHz, sent sample by sample, ≤10 µs filter delay, for Late Pose). A 32 kHz 6-axis IMU costs ≈1.7–1.9 mW in the headset, of which ≈0.1–0.2 mW is the step from 8 kHz (round 16). Bud codecs apply Late Pose after their interpolator.
- Signed first-party profiles carry minimum-phase sets, sensitivity measured on an IEC 60318-4 ear simulator, and the Ear Fit and Hallraum coefficients.
- Atom's LPDDR6X gives Klangkerne ≥10 GB/s and ≈31 MB/s steady for Horizon lines; the SoRT thread places .ablx on Atom in on-package LPDDR6X, with the listener's 15-zone neighbourhood in each SoRT die's 4 MB S5 (SoRT round 9; #20).
- Listening tests pass: excess-phase residual, K19 cluster accuracy (±1 dB), Horizon bank RT60 error, K20 harmonic weights.
- AcoustX sends source zone ids, and the scene record carries K and K_T.

---

## 12. Files
README.md (index) · v1-framing.md · v1-conflicts.md · inherited.md · round-1-proposals.md … round-16.md · joint-power-table.md · control-surface.md · open-questions.md · v2-summary.md (one-page summary) · **REPORT.md (this file)** · deck/ (source of the family-audited report deck, https://claude.ai/artifact/WvhZt6bMN3WWcPfbsX1cWq) · deck-rejected-2026-12-18/ (rejected deck, https://claude.ai/artifact/HakHxGdjA67FwJyM84Zg9e).
