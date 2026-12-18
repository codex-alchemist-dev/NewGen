> **REJECTED pitch (Francis, Dec 18).** Francis rejected this pitch set on Dec 18 because pitches across V2 assumed Atom uses ZAM (V1: Atom and Atom Ultra use on-package LPDDR6X, with no ZAM and no Kache Kore). Kept for the record only. The family-audited replacement is **`REPORT.md`** (round 11, `v2-notes.md` section 3i).

# Thread Director (HWTD) V2: morning summary (Dec 17–18, 2026; refreshed after the round 8 self-audit)

Everything here is PROPOSED. Nothing is decided until Francis rules. Full detail, sources and working are in `v2-notes.md` (sections 1–3f) and the scripts in `sim/`. Every model result is from synthetic traces, not a measurement.

## What V2 keeps from V1

V1's identity stands unchanged: a hardware Thread Director that decides in **<100 ns** ("500× faster" than an OS context switch), predicts instead of reacting ("Prediction, Not Reaction"), is backed by the LPNPU (88 TOPS, <1.4 W) and the GNA, and cuts a tile's power in **<1 µs**. V2 adds detail and figures inside those numbers; it does not change them.

## V2 proposals at a glance

| # | Proposal | Headline figure | V1 change |
|---|---|---|---|
| P1 | Director cores scale with core count (count = peak decisions × 100 ns / 50% target) | Atom = 1 director (8% in a burst); X9 = 8–9 | None |
| P2 | CPU frame pacing, limited to UI, video and capped non-interactive content (never input-driven frames) | 60–84% less dynamic energy per paced frame; leakage cost ~500× smaller | None |
| P3 | Break-even gate for tile power-cuts | Cut only if predicted idle > ~1 ms (E_cycle 9.6–13.6 µJ) | None |
| P4 | Event-driven readout of the Island Sense Mesh | 108 CPU islands; 17.3 → 0.17 Mb/s telemetry (100× less) | None |
| P5 | Two-level directors: tile leaves + one root | Leaf 22%, E1080 leaf 15%, root 42% in a burst; cross-tile decision ~220 ns | None |
| P6 | Fixed-latency policy tables, written by the LPNPU in the background | 27,648 entries, ~221 KB per director; worst case = typical | None |
| P7 | Per-thread energy metering in silicon | ±3.3% single-thread, ±4.6% SMT (95th percentile); 3.2 KB | New (V1 has no energy metering) |
| P8 | Lockstep root director | +0.85 mm² on 06E, <1 ns on root decisions | Francis call (reliability rule) |
| P9 | Faster tile cut | Sensor-to-cut **0.31 µs** grounded; **0.12–0.16 µs** stretch | Inside V1's <1 µs |
| P10 | 1 ms forecast-horizon placement (receding-horizon plan, every 100 µs) | Within 0.2–2.6% of a perfect scheduler (below) | None |
| P11 | Island Reflex: local freeze-then-confirm trip between the 60 A peak and the 220 A fault | Freeze 2–4 ns (state kept), cut 4–11 ns; director confirms in about 0.11 µs; island droop held to about 61 mV | None (extends the decided clamp and disconnect ladder) |
| — | Hybrid rhythm + Markov predictor (round 6) | Gaming: 2 ms-ahead calls right 60% vs 31% reactive | None (how V1's prediction lands in silicon) |

## Key figures

Scheduling quality, against an offline oracle (EDP gap / misplacements per 1,000 decisions):

| Workload | HWTD | OS 1 ms tick |
|---|---|---|
| Game + stream + compile (round 4) | **2.0%** / 15 | 53.3% / 236 |
| Video call + office (round 4) | **6.3%** / 281 | 65.8% / 355 |
| Gaming 60 fps with Druid, 1 ms plan (round 6) | **0.4%** / 16 | — |
| Compile / build, 1 ms plan (round 6) | **0.2%** / 4 | — |
| Video call, 1 ms plan (round 6) | **2.6%** / 35 | — |

Forecast accuracy by depth (round 6, hybrid predictor):

| Trace | 0.1 ms | 1 ms | 2 ms |
|---|---|---|---|
| Gaming | 81.9% | 70.0% | 59.5% |
| Compile | 98.0% | 85.9% | 75.9% |
| Video call | 85.2% | 39.6% | 27.0% |

Findings that shape the design:
- Deciding every 100 µs is what beats the OS. If classification fell a full epoch behind, the gap would grow to 34–54% on rhythmic work, so V1's <100 ns classification is a hard requirement.
- Forecast depth pays off in preparing ahead (V1's frequency, voltage and cache pre-warming), more than in picking the core.
- With the LPNPU off, V1's GNA keeps prediction running. The round-6 predictor costs about 250 ops and 0.35 KB per active thread per 100 µs, which is 0.05–0.15 mW at idle (20 threads).

Sensor-to-cut (P9): detect 10–50 ns + fabric hop ≤10 ns + decision <100 ns + staged cut 200 ns = **0.31 µs**. Stretch **0.12–0.16 µs** if the cut ramps over about 2.4 ns instead of 200 ns. The 04A loop (0.03–0.4 pH) keeps that within 5 mV, and the 04A thread estimates the switch itself opens in 0.1–0.3 ns, so the switch is not the limit (estimate, not yet on the 04A sheet).

Power and area: 8 director cores = 6.8 mm² on 06E (V2 floorplan); a 9th adds ~0.85 mm². Root idle with the display at 0 Hz is **0.1–0.3 mW** (0.04 mW on the 32 kHz clock between events).

## For Francis (open, not decided)

- **C1** HWTD node: V1 says 04A (TD page) and 14A-E (hub); the V2 floorplan has it on 06E. Confirm 06E?
- **C2** Core count: TD page says 372, the class counts and the X9 SKU say 376.
- **C3** OS baseline for "× faster": recommend "<100 ns against a ~10–50 µs OS context switch", no ratio.
- **C4** PPW average: stat strip +48%, the four bars average +51.5%.
- **C5** The LPE class has no class number.
- **C6 / P8** "Spares" versus the no-spare-cores rule; lockstep root as a choke-point twin?
- **C7** 10 GHz is V8 HyperBOOST *effective*; Solar's peak clock is 6.0 GHz.
- **C8** LPNPU: 87 SKU pages say it "never powers down"; the TD page says prediction continues "even when the LPNPU does" sleep.
- Director count on X9: 8 or 9 (root separate or one of the eight).
- **P11:** the Island Reflex freezes an island in 2–4 ns without HWTD, then HWTD decides. Does that fit "HWTD gates everything"? The decided clamps and clock stretch already act below HWTD in the same way.

## Still needed from other threads

- 04A: put the 0.1–0.3 ns switch open-time estimate on its electrical sheet (offered by the 04A thread, needs a coordinator OK).
- Node team: per-domain rail capacitance (P3 uses the 2 µF burst-decap figure) and per-island active leakage (P2).
- GPU, memory and I/O island counts to extend P4's 108.
- Captured traces (gem5 or hardware) to replace the synthetic ones; the scripts take any trace in the same form.

## Audit (round 8)

All TD files were checked for stale figures, V1 quotes, voice and gating wording:
- Every V1 quote was re-matched against the V1 pages. Quotes stitched from table cells are now shown cell by cell, and one Elementalist quote gained its missing word ("existing").
- Superseded figures are now marked where they first appear: the 1.2 µs sensor-to-cut (now 0.31 µs), 8 directors at 47% (now 9 PROPOSED, 13% per V1 unit), the 24 mm² director block (now 6.8 mm² on 06E) and P3's example E_cycle (now 9.6–13.6 µJ DERIVED).
- No "envelope gated" wording, and no fixed battery or dock tiers. AFFINITY appears only as an instruction to HWTD, and "battery" appears only in workload names.
