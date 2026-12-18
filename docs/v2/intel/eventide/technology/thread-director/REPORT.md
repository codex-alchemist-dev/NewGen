# Thread Director (HWTD) V2: complete report (Dec 18, 2026, round 11, family-audited)

Everything here is PROPOSED until Francis rules. It replaces `SUMMARY.md`, which Francis rejected on Dec 18 (pitches across V2 assumed Atom uses ZAM). Every family figure below was checked against the V1 SKU pages (`Intel/Eventide/SKU`, 107 SKUs). Working, sources and scripts: `v2-notes.md` sections 3–3i and `sim/`. Slide deck: https://claude.ai/artifact/4qiDTMC2BHk4LY7tAim68c

## 1. The six families, as V1 builds them

| Family | Largest SKU | Core classes | Threads | Memory | Kache Kore | Prediction runs on | Directors |
|---|---|---|---|---|---|---|---|
| Atom 500 | A7-573U | UHE 2 + LPE 6 | 8 | on-package LPDDR6X, **no ZAM, no DDR6** | **none** | LPNPU, GNA when it sleeps | 1 |
| Atom Ultra 500 | P7-574DX | UHE 2 + LPE 8 | 10 | on-package LPDDR6X, **no ZAM, no DDR6** | **none** | LPNPU, GNA when it sleeps | 1 |
| Core 500 | C9-594H | UHE 4 + LPE 5 | 9 | on-package ZAM, no DDR6 | 0.5–3 GB | LPNPU, GNA when it sleeps | 1 |
| Core i500 | I9-596F | UHP 8 + DP 8 | 24 | DDR6, **no ZAM** | 1–4 GB | **GNA only (no LPNPU, no HNPU)** | 1 |
| Core Ultra 500 | U9-594H | all five, 56 cores | 60 | ZAM + DDR6 | 2–4 GB | LPNPU, GNA when it sleeps | 2 |
| Xeon 500 | X9-598HK | all five, 376 cores | 400 | ZAM + DDR6 | 3–4 GB | LPNPU, GNA when it sleeps | 9 |

No HWTD figure depends on ZAM. The audit fixed three places that had assumed every family carries the Xeon feature set (section 6).

## 2. Proposals

| # | Proposal | Headline figure | Families | V1 change |
|---|---|---|---|---|
| P1 | Director cores scale with core count (peak decisions × 100 ns, 50% target) | 1 director on Atom (8% in a burst) to 9 on X9 | all | None |
| P2 | CPU frame pacing for UI, video and capped content (never input-driven frames) | 60–84% less dynamic energy per paced frame | all; the main lever on Atom and Core 500 | None |
| P3 | Break-even gate for tile power-cuts | cut only if predicted idle > ~1 ms | all | None |
| P4 | Event-driven readout of the Island Sense Mesh | 100× less telemetry (108 CPU islands on X9) | all | None |
| P5 | Two-level directors: tile leaves + one root | leaf 22%, root 42% in a burst; cross-tile ~220 ns | Xeon (Ultra: 2 directors, no hierarchy needed) | None |
| P6 | Fixed-latency policy tables | 27,648 entries, ~221 KB per director; worst case = typical. Written by the LPNPU, **or by the GNA on Core i500** | all | None |
| P7 | Per-thread energy metering in silicon | **±0.58% per rail** trimmed (95th pct.), µW resolution; SMT ±3.9% | all; shared-block list per family | New |
| P8 | Lockstep root director | +0.85 mm² on 06E | Xeon | Francis call |
| P9 | Faster tile cut | sensor-to-cut **0.31 µs**; stretch 0.12–0.16 µs | all | Inside V1's <1 µs |
| P10 | 1 ms forecast-horizon placement | within **0.04%** of ideal on real code | all | None |
| P11 | Island Reflex freeze between the 60 A peak and the 220 A fault | freeze 1.6–4.1 ns (state kept); HWTD decides in ~0.11 µs | all | None |

## 3. Scheduling quality on real code

"Ideal" is an offline oracle that knows every thread's future kinds and work and picks the placement with the least total energy-delay product plus migration cost (exact per-thread dynamic programming; a windowed ILP when capacity binds, which matched it to 1.7e-16). Gap = (policy − ideal) / ideal. Traces are real programs measured with callgrind (gcc cc1, x264 encode, SQLite, Lua), 14,172 windows; limits are in `v2-notes.md` 3h.

| Family (classes) | Compile: HWTD / OS 1 ms tick | Video + SQLite | Lua + SQLite |
|---|---|---|---|
| Xeon 500, Core Ultra 500 (all five) | **0.01%** / 87.7% | **0.01%** / 11.1% | **0.02%** / 8.1% |
| Core i500 (UHP + DP) | **0.02%** / 99.4% | **0.01%** / 10.7% | **0.04%** / 6.4% |
| Core 500, Atom, Atom Ultra (UHE + LPE) | **0.00%** / 0.1% | **0.00%** / 0.0% | **0.00%** / 0.3% |

- Where big and efficient classes sit together (Xeon, Ultra, i500), placement is where HWTD wins: the OS tick is 6–99% off ideal and HWTD within 0.04%.
- On the two-class LP families (Atom, Atom Ultra, Core 500), placement barely matters. **There HWTD earns its keep through gating and wake**: P2, P3, P9 and P11.
- A misplaced HWTD epoch costs +35–56% EDP on Xeon and Ultra and +68–85% on i500 (UHP at ~6 W), but it happens fewer than 0.5 times per 1,000 decisions.

Forecast accuracy on the same real code (hybrid predictor; 0.1 / 1 / 2 ms ahead): compile 87.9 / 76.8 / 75.1%, video 98.1 / 92.9 / 89.2%, Lua + SQLite 97.2 / 92.1 / 89.9%.

## 4. Latency, power and metering

- **Classification**: V1's <100 ns, sourced to Intel's Thread Director (Architecture Day 2021: instruction mix detected "at a nanosecond granularity").
- **Sensor-to-cut**: detect 10–50 ns + hop ≤10 ns + decision <100 ns + staged cut 200 ns = 0.31 µs.
- **Island Reflex**: freeze 1.6–4.1 ns keeps state. A real rail cut takes 3.8–8.2 ns at 90 A and 4.0–10.8 ns at 220 A, staged like MAPG (DATE 2012, 5–14 ns wake on 32 nm). The director confirms in about 110 ns.
- **Root director idle**: about **6 µW at 40 °C, 35 µW at 85 °C**. On Atom that is under 0.1% of V1's 0.05 W Supersaver floor.
- **Scheduling subsystem**: about 5–6 mW active on Atom, Atom Ultra, Core 500 and i500 (i500 adds the GNA predictor at 0.07–0.2 mW). Ultra is 11–13 mW and X9 0.05–0.13 W. The LPNPU adds up to 1.4 W when awake, on the families that have one. V1's "~2-3W Typical" stays the page ceiling.
- **Metering**: ±0.58% per rail once gain is trimmed at test (INA228-class ±0.05% gain error shows this is ordinary). Resolution is 0.25 µW at 0.25 V.

## 5. What the family audit changed

- P6 / P10: Core i500 has no LPNPU, so the GNA runs the predictor and writes the plans. That is 60 MOPS, about 0.001% of its 5 TOPS, at 0.07–0.2 mW. i500 gives up only the learned long-range model, which V1 never promised there.
- P7: shared blocks are now listed per family. Atom: fabric + LPDDR6X. Core 500: fabric + Kache + ZAM. i500: fabric + Kache + DDR6. Ultra and Xeon: fabric + Kache + ZAM + DDR6.
- P1 and power: per-family director counts and power (sections 1 and 4).
- C8 (LPNPU sleeping) applies only to the LPNPU families.
- New finding: on Atom-class parts, the pitch is gating and wake, not placement.
- Not modelled: Atom's last-level misses go straight to LPDDR6X (no Kache), so memory phases stall longer. That widens LPE's lead on memory phases; the ranking holds.

## 6. Defaults taken (PROPOSED; on Francis's list)

C1 HWTD on 06E · C2 376 cores · C3 "<100 ns vs ~10–50 µs OS context switch (500×)" · C4 keep +48% · C5 LPE = Class 4 · C6 no idle spare; lockstep root is the twin · C7 "10 GHz effective (V8 HyperBOOST)" · C8 LPNPU can sleep, GNA keeps predicting (LPNPU families) · C9 V1 power figure as ceiling · X9 = 9 directors · Ultra = 2 directors · P11 kept as freeze-only reflex.

## 7. Limits

- The traces are real code but single-program user-space windows (callgrind). They are not full-system schedules, and the /proc and tracefs captures were not allowed here.
- Class performance and power ratios are assumptions, kept the same across families.
- Island counts beyond X9's 108 CPU islands are not yet sized.

## 8. Round 12 (Dec 18): worst case, wake, heavy load, i500 predictor

Full working: `v2-notes.md` section 3j; scripts `sim/worst_case.py`, `sim/gating_wake.py`, `sim/heavy_mix.py`.

- **Worst case**: on real code the worst whole-trace thread is 0.05% from the offline oracle (i500, video encode). The worst trace overall is the synthetic video call: 6.3% on X9 and 4.4% on Atom. Worst 1 ms window on real code: 9.3%.
- **Gating and wake** against an OS idle governor (Linux intel_idle Alder Lake-L C-states, 230 µs C10 exit):
  - Core-island power is at parity.
  - Every predictable event (frames, audio, timers) wakes in **0 µs with pre-wake**, against 230 µs on the OS path.
  - Against an OS held shallow by device deadlines, **package power falls 5.3–7.6×** during playback and scrolling: Atom 39 → 5.4–7.4 mW; larger parts 392–395 → 52–62 mW.
- **Heavy mixed load on X9** (314 threads): game latency phases are **2.4× faster at p99 (50 vs 122 µs)**, with **90× fewer over budget** (0.4% vs 36%). Game frame CPU p99 is 10% shorter. Encode fps and compile joules are equal within 1%.
- **Core i500 GNA predictor**: plan refresh 0.2–0.5 µs per 100 µs epoch, the same order as the LPNPU path. Decisions stay <100 ns from the tables. The compute part is power-gated between epochs and pre-woken by the epoch timer, which brings it to 0.05–0.15 mW.
