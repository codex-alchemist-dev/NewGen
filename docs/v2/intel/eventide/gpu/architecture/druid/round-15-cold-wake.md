# Druid V2 round 15: cold wake, from fully cut to the first rendered frame (proposed, awaiting Francis)

> **REJECTED (Francis, Dec 18 2026).** Every V2 proposal in this file is rejected. Only Francis's own picks stand (see V1-AUDIT.md §4). V1 is re-audited verbatim in V1-AUDIT.md.


> **Correction (round 18):** the Atom figures here assumed ZAM. Atom uses LPDDR6X with no Kache. See round-18-family-audit.md §4 (D29).


Script: `round15/round15.py`, output `round15/results.txt`. Figures are estimates. Each one is carried from round 3 §5 or §5b, marked as assumed, or sourced (V1 ZAM ~1.2 pJ/bit). The budget for "not noticeable" is one frame at 120 Hz, **8.33 ms**.

## What V1 already does (not new)
- Thread Director's prediction channels prepare hardware before work arrives: "cores are awake, scaled, and cache-warm the moment work lands", including "cache pre-warming before threads become runnable".
- The GPU channel: "Complex shaders detected last frame? Druid DVFS is pre-scaled before the next command buffer arrives."
- The LPNPU is "co-piloting the Hardware Thread Director with predictive AI task dispatch".
- Per-EU power gating: "deep sleep state within a single clock cycle, and wake within two cycles".

Predicting wakes is therefore V1. This round sizes Druid's full-cut wake and adds hardware that makes each wake shorter and cheaper.

## 1. The wake ladder (85 °C)
| State | Residual | Wake to first instruction | Wake to first frame ready |
|---|---|---|---|
| Warm-cut (PLL locked, L2 retained) | 3.7 mW | ~0.1 µs (rail 49 ns, HWTD 50 ns, Blink restore 5 ns) | **~0.3 µs** (+0.2 µs shader warm from L2) |
| Deep-cut (PLL off, L2 retained) | 1.7 mW | ~1.6 µs (+1.5 µs PLL lock) | **~1.8 µs** |
| Full cut (L2 dropped) | ~0.05 mW | ~1.6 µs | **~10 / 30 / 109 µs** with demand refill (canvas / light game / AAA) |

- **Where the state lives.** About 2 Mbit of config and state sit on-die in GPU Blink NV flops (round 1), so restore takes ~5 ns and reads nothing from Kache or ZAM. The GRF is not saved because cuts fall on frame boundaries. What a cold wake has to reload is the L2 working set, ~240 KB of shader code, constants and descriptors (12 KB per core), and the GPU TLB (~2 µs of page walks, assumed).
- **First-frame working set (assumed):** WebGL canvas 1 MB, light game 4 MB, AAA the whole 16 MB L2.
- **Even the slowest case**, an AAA frame after a full cut with demand refill, takes **~109 µs = 1.3% of a 120 Hz frame**. A cold wake is already below the threshold of notice. The proposals below make it cheaper and push it toward zero on the critical path.

## 2. Energy per wake and the break-even gaps
| Gap | Policy (85 °C) | 25 °C |
|---|---|---|
| < ~2.5 µs | clock-gated idle (only inside a frame) | same |
| > ~2.5 µs | warm-cut | same |
| > ~1.5 µs with D22 or D24 (PLL lock hidden) | deep-cut | same |
| > 6 / 24 / 98 ms (canvas / light game / AAA working set) | full cut, L2 dropped | 10 / 41 / 164 ms |

- Cold-wake energy from ZAM: **0.014 / 0.044 / 0.165 mJ** (canvas / light game / AAA). The cost is mostly the L2 refill at ~1.2 pJ/bit. A warm wake costs 1.3 µJ.
- **Druid is never kept on.** Clock-gated idle lasts at most ~2.5 µs, inside a frame. Every longer gap is a cut. Round 3's single break-even (0.24 s, L2 retention alone) becomes a break-even per working set, because the refill cost is what deep-cut saves.

## 3. Hiding the wake (V1 prediction plus D22)
- **Game launch.** A launch spends hundreds of ms to seconds on device creation, shader/PSO compiles and asset loads before the first draw. V1 TD sees the 3D device being created and wakes Druid. A ~0.1 ms cold wake never reaches the critical path.
- **WebGL canvas, static → animating.** The trigger is a user input or a page timer. For input, HWTD sees the HID event routed to a window that owns a 3D surface and starts the wake. That is a new channel input for V1's GPU prediction. The page's JavaScript then runs for ~1 ms or more before the first draw, while the wake takes ~3 µs with D23. For timers, the first frame pays ≤ ~10 µs, then D22 hides every later frame.
- **Periodic frames.** D22 (round 14) relocks the PLL ahead of each vsync, so deep-cut costs zero latency.

## 4. Over-engineering the cold wake (proposed)
| # | Item | Grounded / stretch | Canvas | Light game | AAA |
|---|---|---|---|---|---|
| — | Demand refill (baseline) | — | 10.4 µs | 30.0 µs | 108.7 µs |
| D23 | **Hot-set snapshot** | grounded | **3.0 µs** | **10.9 µs** | **42.3 µs** |
| D24 | **Instant-on clock** | grounded | 3.0 µs | 10.9 µs | 42.3 µs |
| D25 | **Kache parking** (not on Atom) | grounded design, figures assumed | **1.5 µs** | **4.6 µs** | **17.2 µs** |
| — | Started early by V1 TD prediction | V1 | 0 on the critical path | 0 | 0 |

- **D23 Hot-set snapshot.** At cut time, Druid writes the tags of the last frame's hot L2 lines and its TLB entries into a small table in GPU Blink NV flops. On wake, the L2 controller streams exactly those lines from ZAM at the 400 GB/s burst, overlapped with the clock start, and replays the TLB fills. Demand misses at an assumed ~160 GB/s effective become one bulk stream. Precedent: cache and TLB warm-up snapshots in checkpoint/restore research, and hardware prefetch tables.
- **D24 Instant-on clock.** An all-digital PLL restarts from its stored oscillator code and reaches frequency in ~100 ns instead of a 1.5 µs fast lock. On its own this cuts deep-cut wake from 1.8 µs to ~0.4 µs. On a full-cut wake the refill hides it. Precedent: fast-relock ADPLLs with a stored DCO code.
- **D25 Kache parking.** When HWTD drops the L2, the hot lines are written as victims into Kache Kore instead of being discarded. The next wake refills from Kache (assumed ~1 TB/s at ~0.3 pJ/bit) instead of ZAM. Cold-wake energy falls to **0.006 / 0.014 / 0.044 mJ**, and the full-cut break-even shortens to **4 / 8 / 27 ms**. This fits Francis's "power cutting stuff like memory is bad": the data moves to memory that stays powered rather than being lost. Atom has no Kache and stays on D23. Must come true: Kache capacity for up to 16 MB of victim lines per Druid cut, shared under Kache's own policy.
- **Stretch, considered and not proposed: a first frame from the display tile.** On a game resume (for example alt-tab back), the display tile's late-warp engine would show the last frame warped by the new camera while Druid wakes. It is not needed, because the wake is already ≤ ~0.1 ms, and it would show a stale frame.
- **Not proposed: non-volatile L2 ways.** That would be a new bitcell, and the 06E node is locked.

## 5. Headline figures (proposed)
- **Fully cut to first frame:** ~1.5–17 µs with D23 + D24 + D25, and ~3–42 µs on Atom with D23. That is **0.02–0.5% of a 120 Hz frame**.
- **Wake energy:** 1.3 µJ warm; 6–44 µJ cold with Kache parking.
- **Full-cut residual:** ~0.05 mW.
