> **REJECTED pitch (Francis, Dec 18 2026)** because V2 pitches assumed Atom uses ZAM. Kept as a record. Use [REPORT.md](REPORT.md) (family-audited, round 17).

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


# Klangkerne V2 · Summary for review (rounds 1–14, joint power table, control surface; self-audited Dec 17 2026)

Status: **every item here is Proposed.** Nothing is kept until Francis decides. This file only gathers what rounds 1–13 already contain, with figures and where to find them. It is not a page plan. Each figure's basis, cost and "must come true" are in the round named.

## 1. Spec sheet: V1 against V2 proposed

| Spec | V1 (quoted) | V2 proposed | Round |
|---|---|---|---|
| Dynamic range | "125 dB" A-weighted | ≥130 dB unweighted (≈132 dB(A)) at every volume step; design point ≈135.6 dB; 140 dB moonshot from −10 dB volume down | 3, 4 |
| …across temperature | — | ≥134.3 dB design point at 125 °C, ≈137 dB at −55 °C; 130 dB held everywhere | 13 |
| THD+N, 1 kHz | "<0.005% THD+N @ 1kHz, −3dBFS" | ≤−120 dB (0.0001%) | 5 |
| THD+N, 20 kHz | — | ≤−105 dB | 5 |
| Crosstalk | — | balanced ≤−130 dB; single-ended at the jack ≤−110 dB | 5 |
| Headphone drive | "200mW @ 32Ω" | 200 mW @ 32 Ω balanced (S-Master Drive, class-G); adaptive 8–600 Ω | 2, 4 |
| Headphone output impedance | (line out "<100Ω") | <0.1 Ω, or a chosen virtual value | 4 |
| Inputs | input channels named, no spec | 8 digital mics; headset ADC ≥100 dB(A); line-in ≥120 dB(A), 125 stretch | 12 |
| Monitoring round trip | — | ≈0.25 ms | 12 |
| Head turn to ear, wired | (V1 raw 2.9 ms; full RT 6.5 ms) | ≈0.36 ms physical (Stream profile); ≈0 perceived (prediction error <0.001°) | 6, 7, 8 |
| Head turn to ear, Wi-Fi headset | — | ≈4–6 ms physical; ≈0.1° error | 6 |
| Sample-rate conversion | — | ≤−150 dB hardware ASRC, fixed point (Tier-Invariant) | 3, 8 |
| Native formats | "44.1kHz–384kHz/8–32-bit" | + native DSD, bit-perfect 384 kHz path | 3 |
| Tiefton | "up to 48 modes", "48 biquad resonators", 0.9 mW | 48 discrete modes kept + cluster resonators; bank 128 (256 live rooms); ≈0.11 mW at 3 kHz multirate | 8 |
| Power: full acoustic / raw / idle | 412 / 31 / 1.8 mW | peak held at 412 mW by an HWTD cap on the coincident Klangkerne + SoRT sum; raw ≈7–14 mW; idle ≈0.2 mW (K23 cut); new Trickle state ≈1.2–1.3 mW on headphones (≈16 mW on speakers, transducer-dominated) | 10, 11, joint table |
| Power: V1 reference scene, whole tile | (SoRT "118 mW") | ≈41–47 mW with T7 (SoRT 4.6 mW, Sonoral-confirmed); ≈48–54 with S7 late paths | joint table |
| Wake, Trickle → raw | — | ≈2–5 µs; full spatial <0.2 ms | 11 |
| Reliability | — | twin audio PLL, N+1 pump, ECC on coefficients; ≤0.1 FIT planning share | 13 |

## 2. Proposals, one line each

| ID | Name | One line | Round |
|---|---|---|---|
| K1 | Klang Cores | the DSP grid as 8 identical, separately gated audio cores on every SKU | 1 |
| K2 | Deadline scheduling | HWTD schedules audio jobs earliest-deadline-first (detail of V1 HWTD) | 1 |
| K3 | Micro-block raw path | raw path in small blocks, matching V1's 1.0 ms mixer figure | 1, 2 |
| K4 | Partitioned convolution | zero-delay partitioned convolution; HRTF folded into the IR; frequency-domain mix | 1, 3 |
| K5 | Echo reference tap | sample-aligned reference for the GNA echo canceller | 1 |
| K6 | Speaker Guard | excursion and thermal protection for built-in speakers | 1 |
| K7 | Sweet Spot Follow | head-tracked crosstalk cancellation on speakers | 1 |
| K8 | Room Fit | Tiefton fitted to the real room from a measurement | 1 |
| K9 | Haptics | **flagged: may change the tile's point; recommend parking** | 1 |
| K10 | S-Master Drive | fully digital output stage, class-G pump, capacitive feedback | 1–4 |
| K11 | Full object counts | Atmos/DTS:X at full object counts | 1 |
| K12 | Audio clock master | one audio clock for the system; inputs and outputs on it | 1, 12 |
| K13 | Tiefton Live | event-driven modal re-solve on geometry changes | 1, 8 |
| K14 | Native DSD, bit-perfect | DSD and bit-perfect 384 kHz to the output | 3 |
| K15 | Hardware ASRC | ≤−150 dB ASRC that also applies SoRT's Doppler | 3, 8 |
| K16 | Late HOA rotation | rotates SoRT's 7th-order field at output (Sonoral "Acoustic Timewarp") | 5 |
| K17 | Ear Fit | laptop speakers and bud mics refine V1's photogrammetry HRTF delta | 7 |
| K18 | Level-True Listening | true eardrum SPL: ISO 226 loudness compensation, H.870 dose meter | 7 |
| K19 | Tiefton Deep Bank | discrete modes below Schroeder + cluster resonators to 300 Hz | 8 |
| K20 | Phantom Bass | missing-fundamental bass on small speakers; modal path has no IMD | 9 |
| K21 | Hearing Fit | calibrated hearing test + Media Assist; **hearing-aid mode flagged for Francis** | 9 |
| K22 | Trickle Playback | playback state below V1 raw mode, chosen by HWTD from what is addressed | 10, 11 |
| K23 | Core-grain power-cut | V1 power-cut applied inside the tile; leakage 1.8 → ≈0.5 mW in Trickle | 11 |
| K24 | Capture path | mics, headset ADC, 120 dB line-in, ≈0.25 ms monitoring | 12 |
| H1–H5 | Headphone side | load sensing, impedance fingerprint, adaptive drive, output impedance, load-aware Hallraum | 4 |
| — | Stream profile / Stream Lane | per-sample head-tracked path inside V1's Hallraum domain (**item on Francis's morning list**) | 8 |
| — | Tier-Invariant support | K15 fixed point, source-ID-order sum, Sonoral D4 fixed swap point (lowest tier Atom with T7 + T8: K = 1 to ≈197k paths, K = 2 to the 303k maximum) | 8, 10 |
| — | Horizon Tail (Klangkerne side) | far-zone tails from Sonoral's G_b and t₀: shared ZAM delay lines, RT60-clustered FDN banks, ≈3.5 mW at 64 zones × 4 listeners | 14 |
| — | Control surface | user / title / HWTD-only controls mapped onto V1's Sonica groups | control-surface.md |

## 3. For Francis (gathered from the rounds and the coordinator's notes)
- Q1: bond naming ("Foveros 2.0 hybrid bond · ASSI 2.0" in V1 tile text against "FOveros 2.0" in the hub). His naming call. Not a typo claim.
- Q7: whether the micro-step electrical features apply to 14A-E (nodes locked, nothing proposed).
- K9 haptics: park or keep.
- K21 hearing-aid mode (medical device).
- Stream Lane (item, not a decision).
- Q12: hardware mic-mute and indicator (costs area; zero-cost security rule).
- Open questions as they stand (open-questions.md, each with a recommendation):
  - Q2: boundary with SoRT. Keep V1's split; Wave Lane and Room Fit are joint items.
  - Q3: GNA as its own tile (generator) or on Klangkerne (GNA page line). Recommendation: own tile, with K5's direct reference path.
  - Q4: Tiefton wording, page (modal correction) against catalog/SKU (resonance synthesis). Recommendation: the page's definition.
  - Q5: the "Smart Sound: Yes" and "HDA: Yes" rows. Recommendation: compatibility interfaces Klangkerne presents to the OS.
  - Q6: Sonica against "Intel × B&O Sound API", and Alloy OS against "Eventide OS". Recommendation: the tile page names (Sonica, Alloy OS).
  - Q8: analog output route (K10 needs 1.8 V-tolerant devices on 14A-E, unpublished). Recommendation: propose K10 with the external-amplifier fallback stated.
  - Q10: node for the DSP array. Recommendation: stay on 14A-E (approved assignment).
  - Q11: latency figures, 6.5 ms (tile) against 6.4 ms (Sonoral), and the raw path's block size. Recommendation: keep 6.5 ms and state the block size.
- V1 conflicts #1–19 (v1-conflicts.md), especially #13 (analog on 14A-E) and #19 (Tiefton 48 modes against the 140–220 Hz blend).

## 4. Corrections made along the way (so nobody reads an old figure; superseded tables carry a note in their round)
- Round 3 feedback power was wrong (it ignored V²/R). Round 4 §4b fixed it with capacitive feedback.
- Round 1 K13 said 48 modes reach 200 Hz. They reach about 140 Hz in 100 m³ (round 8).
- The round 11 memory-retention wording now points to Druid round-3-figures.md D15 (per Francis, relayed). Retention is a design choice, and the deep cut is HWTD's choice.
- Round 2 K4 power (~2.8 mW at 64 sources) is superseded by round 3 (≈1.8 mW).
- Round 6 head turn to ear (≈1.3 ms) is superseded for wired by round 8 (≈0.36 ms).
- Round 10 Trickle (≈2.9–3.4 mW) is superseded by round 11 (≈1.2–1.3 mW).
- Round 10 D4 figures now cite Atom as the lowest tier (≈197k / 303k paths with T7 + T8), replacing Core 500's ≈200k / 400k and an interim 221k / 340k.
- Joint power table: the SoRT reference scene is 4.6 mW with T7 / 7.1 without (Sonoral), replacing 6.0.

## 5. Self-audit (Dec 17, coordinator ask)
- Every quoted string was checked against the V1 corpus by script. The V1 quotes match. Some match only with table-cell separators joined, such as the Hallraum tier rows and "Mixer / DSP path 1.0 ms" from the waterfall chart. One unverified third-party quote was turned into a paraphrase (TI, round 1 K6). One quote had a colon inserted, now removed (round 11). One V1 spec quote is now verbatim (this file).
- The phrase "envelope gated" is gone from every file, even in negations. The wording is now "HWTD gates everything".
- "FOveros 2.0" is used for the package. "Foveros 2.0 hybrid bond" appears only where V1 itself writes it (Q1).

**V1 restored (Dec 18, V1 audit):** V1 ray budgets apply (Sonoral and every SKU page): Core 500 ×1 cluster, 6,144 ray-paths per 128-sample block, 64 sources; Atom, Atom Ultra, Core i500 and Core Ultra ×2, 12,288, 128; Xeon ×4, 24,576, 256. The earlier V2 path counts are withdrawn. V1's 8 octave bands apply everywhere ("8-octave-band payload per ray", "64 × 8 bands × 16-bit", ".ablx … eight 8-bit values", `ACX_BANDS_OCTAVE_8`); the 16-band adoption in round 18 is withdrawn.
