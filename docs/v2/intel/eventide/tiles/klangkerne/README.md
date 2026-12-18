# Klangkerne V2 (audio DSP base die · Intel 14A-E) — design notes

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC): every V2 proposal in this file is rejected for now.** Only decisions Francis picked himself stand. See [V1-AUDIT.md](V1-AUDIT.md).


Working notes from the "Design Klangkerne V2" thread (started Dec 17 2026, at Francis's request through Lumen, alongside Druid, 2DKR and SoRT V2). Document only: technologies, research, decisions, sources. No page plans.

Status tags: **Kept** (Francis decided) · **Proposed** (awaiting Francis) · **Open** (still being worked). As of Dec 17, nothing in this folder is Kept.

Scope: the Klangkerne base die (18 mm², Intel 14A-E): mixer/DSP grid, FDN and convolution engines, Tiefton, Hallraum output stage, codec bridge, Atmos/DTS:X renderers, analog output, Sonica. The SoRT die stacked on top has its own V2 thread; items that touch the boundary are marked and listed in open-questions.md.

| File | Topic |
|---|---|
| [v1-framing.md](v1-framing.md) | V1 Klangkerne page, hub, catalog, SKU and partner-page text, quoted verbatim |
| [v1-conflicts.md](v1-conflicts.md) | V1-vs-V1 and V1-vs-real-world conflicts, with sources |
| [inherited.md](inherited.md) | What Klangkerne inherits from the locked nodes, standing rules and other V2 threads |
| [round-1-proposals.md](round-1-proposals.md) | Round 1 proposals K1–K13 with precedent, cost and what must come true |
| [round-2-numbers.md](round-2-numbers.md) | K10 output stage and noise budget, K4 load, K3 tie, power table, latency waterfall |
| [round-3.md](round-3.md) | 130 dB on-tile headline, K4 frequency-domain mixing, K14 native DSD, K15 hardware ASRC, open-item status |
| [round-4.md](round-4.md) | 140 dB moonshot rung, headphone sensing and impedance-adaptive drive, review fixes (feedback power, DR basis, correlated noise) |
| [round-5.md](round-5.md) | THD+N and L/R crosstalk budgets, updated output-spec set, K16 late HOA rotation (Sonoral Acoustic Timewarp) |
| [round-6.md](round-6.md) | Pose-to-ear 1.3 ms physical with 8 kHz IMU + prediction to ear time; minimum-phase Hallraum quality cost and profiles |
| [round-7.md](round-7.md) | Predictor model (constant acceleration, error < 0.001°); K17 Ear Fit acoustic HRTF refinement; K18 Level-True Listening (loudness compensation + sound-dose meter) |
| [round-8.md](round-8.md) | Sonoral asks: per-sample Stream profile (wired head turn ≈0.36 ms); Tier-Invariant K15 fixed point + source-ID-order sum (+3 more conditions); Tiefton mode count and K19 Deep Bank |
| [round-9.md](round-9.md) | Round 8 housekeeping (hop ≤10 ns per PR 525); K20 Phantom Bass (modal harmonic resonators, no IMD); K21 Hearing Fit (calibrated hearing test + Media Assist; hearing-aid mode flagged) |
| [round-10.md](round-10.md) | Confirms Sonoral D4 Deterministic Race (+3 details); K22 Trickle Playback (≈3 mW headphone playback state below V1 raw mode); per-listener cost for Sonoral Q7 |
| [round-11.md](round-11.md) | K23 core-grain power-cut inside Klangkerne: Trickle leakage 1.8 → ≈0.5 mW, Trickle on headphones ≈1.2–1.3 mW; wake to raw ≈2–5 µs (retention), spatial <0.2 ms |
| [round-12.md](round-12.md) | Round 11 memory wording fixed; K24 capture path (8 digital mics, headset ADC, 120 dB line-in, one clock with output, ≈0.25 ms monitoring round trip) |
| [round-13.md](round-13.md) | Decided reliability/temperature rules applied: 130 dB held −55…125 °C (≥134.3 dB design point), twin audio PLL, N+1 class-G pump, ECC/scrub on coefficients, DICE at pump/PLL control, output EM sizing, DAC→ADC idle ageing monitor, ≤0.1 FIT planning share |
| [round-14.md](round-14.md) | Horizon Tail, Klangkerne side (Sonoral round 12): t₀ taps on shared per-zone delay lines in ZAM, G_b shaping, RT60-clustered Horizon FDN banks (≈3.5 mW at 64×4), 40 B record accepted |
| [round-15.md](round-15.md) | Review challenges: Late Pose (pose applied at the output, head turn to ear ≈0.07 ms in-ear) and the five sources of room-model data |
| [round-16.md](round-16.md) | Bluetooth buds (≈20–35 ms plain, ≈0.07 ms with Late Pose in the bud), the 135.6 dB design point's basis and levers, headset power of a 32 kHz IMU (≈1.7–1.9 mW) |
| [round-17.md](round-17.md) | Family audit after Francis's Dec 18 rejection: Atom/Atom Ultra have no ZAM and no Kache (LPDDR6X), Core i500 no ZAM and no NPU, Core 500 no camera; twelve fixes (F1–F12) and re-computed figures |
| [round-18.md](round-18.md) | Withdrawn: SoRT's 16 half-octave bands. V1's 8 octave bands restored (V1 audit) |
| [round-19.md](round-19.md) | Family facts re-checked against the V1 family pages: all hold; Kache on every family except Atom |
| [V1-AUDIT.md](V1-AUDIT.md) | Verbatim V1 audit after the Dec 18 rejection: every V1 fact quoted with page refs, 26 places V2 missed or contradicted V1, V1 technology roster |
| [V1-TECHNOLOGIES.md](V1-TECHNOLOGIES.md) | All 28 V1 technologies written in verbatim, plus Ford lineage and the B&O wH105 headphone (BangOlufsen/wH105/); two V1 vs Francis-pick clashes listed for Francis |
| [REPORT.md](REPORT.md) | Complete V2 report, family-audited (replaces the rejected one) |
| [REPORT-rejected-2026-12-18.md](REPORT-rejected-2026-12-18.md) | Rejected pitch (Francis, Dec 18), kept as a record |
| [v2-summary.md](v2-summary.md) | One-file summary for review: V1 vs V2 spec sheet, K1–K24 + H1–H5 one-liners, items for Francis, corrections |
| [joint-power-table.md](joint-power-table.md) | Joint Klangkerne + SoRT power by state and V1 domain (draft; SoRT rows owned by Sonoral/SoRT) |
| [control-surface.md](control-surface.md) | Who sets what: user / title / HWTD-only controls for K1–K24 and H1–H5, mapped onto V1 Sonica groups |
| [open-questions.md](open-questions.md) | Q1–Q12 for the coordinator, each with a recommendation |

Order of work: V1 read → conflicts → round 1 → polish loops on what Francis keeps → Klangkerne as a whole (power, latency, output specs).
