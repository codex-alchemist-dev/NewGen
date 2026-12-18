# SoRT V2 round 7: dynamic scenes

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

Status: **Proposed, awaiting Francis.** The coordinator asked for this round on Dec 17: measure how moving geometry (doors, crowds, destructible walls) hurts the ~121×. Cover refit against rebuild per audio block, the cost of a stale BVH in accuracy and in locality, and inventive routes.

## V1 first (re-read Dec 17)

V1 already covers most of the dynamic story, so none of the following is re-proposed:
- **Two levels.** "The same TLAS the GPU refits for rendering, pointing into the 14–60 MB .ablx acoustic proxy." A static/dynamic split over instanced BLAS is V1 behaviour.
- **Refit covers rigid motion.** "Runtime refit covers transforms and visibility; it does not re-decimate."
- **The Symbiotic BVH Pipeline builds, never SoRT.** It has two stages: "Top-tree rebuild / resort" on DP/UHE, and "leaf-level bbox refit" on SPE/LPE. Elementalist's Persistent Hierarchy Residency "pins the static world-geometry BVH in Kache Kore's 4 GB across frames; only dynamic subtrees are refit by SBP each frame."
- **Latency budget.** "TLAS refit visibility 0.8 ms" in the 6.5 ms waterfall.
- **The IR Assembler.** "A TLAS refit raises the dirty flag and flushes stale energy" from its 8-frame history.
- **Design debt, stated by V1.** "Fully dynamic geometry (destruction beyond TLAS refit granularity) inherits stale acoustic proxies until the next bake."

So round 7 measures V1's dynamic path with figures, and adds only what V1 lacks.

Tools, in `tools/locality/`:
- `trace3.c` has a new dynamic layer: `DYN`, `NDYN`, `DPOL`, `AGE`, `DQ`. Outputs: `round7_dynamic.out`, `round7_dynamic_gain.out`, `round7_age.out`, `round7_timing.out`, `round7_dirty.out`.
- `dynacc.c` and `dyn_metrics.py` produce `dynacc.out`.

The model:
- Movers sit in their own BLAS, under the static one as in V1's TLAS.
- Every segment traces the movers, then the static BLAS up to the movers' hit.
- Each update invalidates mover nodes in the L0s. S5 and Atom's store take the SBP's pushed copy, as in V1's "completed nodes stream into Kache Kore".
- Config I with T7 (SAH), 198,000 paths per block.

## 1. What movers cost in gain

| Scene | Movers | Mover node visits per path | Total node visits | R4 gain | Atom gain |
|---|---|---|---|---|---|
| Rooms | none | — | 30.5 | 143× | 65× |
| Rooms | **384 swinging doors** (1 × 2.1 m, 1 s per swing) | 8.9 | 37.6 | **118× (−17%)** | 63× |
| Museum | none | — | 30.5 | 125× | 46× |
| Museum | 256 people (1.4 m/s random walk) | 6.1 | 36.2 | 108× (−14%) | 41× |
| Museum | **1,024 people** | 9.8 | 37.8 | **105× (−16%)** | 41× |
| Urban | none | — | 29.5 | 126× | 36× |
| Urban | 1,024 people on the streets | 6.0 | 35.4 | 108× (−14%) | 33× |

**What this says:**
- **The cost is traversal, not memory.** Every segment also walks the mover tree (6–10 extra node visits). L0 hit rates barely move (93–97%), because mover trees are small (0.07–0.11 MB).
- Refit, rebuild and the motion-quantum refit (section 2) give the same gain within 1% when the tree is fresh. They differ in CPU cost and in how quickly the tree decays.

## 2. Refit against rebuild per audio block (work on the Symbiotic BVH Pipeline)

These times come from this simulator's own unoptimized single-thread builder on the container CPU, so they are upper bounds. A production binned-SAH builder is several times faster.

| Movers | Triangles in mover BLAS | Refit per update | Full SAH rebuild |
|---|---|---|---|
| 384 doors | 768 | 32 µs | 1.1 ms |
| 256 people | 3,072 | 133 µs | 5.7 ms |
| 1,024 people | 12,288 | 525–558 µs | 27–29 ms |

How a refit-only tree decays (museum, 1,024 people, refit every block, no rebuild):

| Time since last rebuild | 0 | 0.5 s | 1 s | 2 s | 4 s | 10 s | 60 s |
|---|---|---|---|---|---|---|---|
| Mover node visits per path | 9.8 | 11.3 | 12.8 | 16.4 | 21.8 | 32.6 | 146 |
| R4 gain | 105× | ~99× | ~95× | ~88× | ~79× | 68× | **26×** |

Doors never decay (they rotate in place: 118× at 0, 10 and 60 s).

**What this says:**
- **Refit every block fits easily.** 0.56 ms is about a fifth of a 2.67 ms block on one SPE/LPE core, and it stays inside V1's 0.8 ms "TLAS refit visibility" slot.
- **A full rebuild every block does not fit** for a big crowd (27 ms on this builder).
- **A refit-only crowd tree must not live long.** Walkers spread their boxes across the hall, and by 60 s the gain falls 4×.
- **Proposed cadence (V1's two-stage SBP, given numbers):** leaf refit every block on SPE/LPE, and a top-tree rebuild every ~0.25 s on DP/UHE for crowd-class movers. That keeps the loss under ~5% and costs ~28 ms per 0.25 s ≈ 11% of one core on this builder, ~1–3% with a production builder (estimate). Doors and other hinged movers need refit only.

## 3. Stale geometry: accuracy

`dynacc.c` uses two rooms of 6 × 5 × 3 m sharing a wall with a 1 × 2.1 m doorway. The source is in room A and the receiver in room B, out of line of sight. 400,000 paths per case. Seed noise is ±0.1 dB on energy and ±0.15 dB on C50.

**Doors: what a door's angle does to the sound in room B** (geometry, relative to fully open):

| Door angle | 0° (closed) | 15° | 30° | 45° | 60° | 90° |
|---|---|---|---|---|---|---|
| Energy in room B | −39.6 dB | −6.9 dB | −3.9 dB | −1.8 dB | −0.7 dB | 0 |

A door matters a great deal, so a stale door (V1's proxy keeps whatever was baked) is wrong by up to 40 dB. A door must be live.

**Destructible wall.** A 1.2 × 2 m hole blown in the shared wall, door closed, 30 debris pieces on the floor:

| Case | Energy in room B against truth | Early (0–50 ms) | Late | C50 dB | EDT s |
|---|---|---|---|---|---|
| Truth: hole + debris | 0 | 0 | 0 | −1.40 | 0.929 |
| **V1 stale proxy** (wall intact "until the next bake") | **−39.0 dB** | −36.9 dB | −41.7 dB | +3.44 | 2.32 |
| Hole as a portal toggle (R2 below), no debris | +0.11 dB | +0.22 dB | +0.02 dB | −1.20 | 0.921 |
| **Hole as a portal toggle + debris as one scattering volume (T8)** | **−0.09 dB** | −0.11 dB | −0.07 dB | −1.44 | 0.925 |

V1's own design debt is the largest accuracy error in this whole study: **39 dB** in the next room. Locality staleness, by contrast, costs gain, not accuracy, because a refit is geometrically exact.

## 4. Inventive routes (proposed)

**R1. Doors as portal toggles (reuses the Horizon Tail portal entry, round 6).**
- **What.** A door is not geometry at all. Its doorway is a static portal quad with a Material LUT entry whose transmission τ the driver writes each block from the door's angle. A ray crossing the doorway passes with probability τ or reflects as off a closed door.
- **Accuracy.** Against real swinging-door geometry, with a **linear law τ = angle / 90°**: energy within 0.3–0.9 dB, C50 within 0.2–1.0 dB, EDT within 3.5%, at 15–60°. The physically naive law τ = 1 − cos(angle) is 2–7 dB too quiet, because rays slip past the panel obliquely. **Proposed:** the bake tool fits a τ(angle) table per door shape, 8 entries of 1 byte.
- **Gain.** Doors stop costing traversal. The rooms scene goes from 118× (doors as movers) to **~141×**: round 6 measured portal quads under SAH at +1% node visits.
- **SBP and IR Assembler.** Refit work for doors drops to zero, and a door no longer triggers a refit flush.
- **V1 check.** Uses V1's Material LUT and Coefficient Fetch, and the 64-bit residency mask from round 6. No new block.

**R2. Destruction as portal toggles + debris volumes (answers V1 Design Debt 02).**
- **What.** The bake tool pre-cuts destructible walls along their fracture-capable regions into portal quads, with τ = 0 while intact. When the game breaks a wall, the driver sets τ = 1 for those portals in the same block and drops a T8 debris volume at the base.
- **Accuracy.** 0.1 dB of truth, against V1's 39 dB stale error. Latency: the next audio block (2.67 ms), with no rebuild and no new bake.
- **Fallback.** Arbitrary procedural destruction still needs S9's runtime re-decimation on the SBP.
- **V1 check.** Answers V1's stated debt without changing "RT silicon never builds trees".

**R3. Motion quantum for refits.**
- **What.** The SBP skips a mover's refit until some vertex has moved more than DQ = 1 cm (a quarter of the 8 kHz wavelength, 4.3 cm). Between refits SoRT sees geometry at most 1 cm old.
- **Measured.** 0.33 updates per block for walkers (one every 3 blocks), with no change in gain (104–108× vs 105–108×). That cuts refits and L0 invalidations by 3×.
- **Accuracy.** A 1 cm geometric error is ≤ 0.06 ms of path delay, far below the 1 ms echogram bin.

**R4. Scoped dirty flag in the IR Assembler.**
- **What.** In V1, every TLAS refit "raises the dirty flag and flushes stale energy". With movers refitting every block, that would flush the 8-frame history every block and lose up to 8× of temporal averaging.
- **Proposed.** The TE tags each path that hit a mover's BLAS (one bit per path). A refit flushes only the taps from tagged paths.
- **Measured share of paths that touch a mover.** Museum with 1,024 people: 29.0%. With 256 people: 4.5%. Urban with 1,024 people: 2.5%. Rooms with 384 doors: 27.3% (0% with R1).
- **Effect.** 71–97.5% of the IR keeps its 8-block history. Cost: one bit per path in the TE and a tag compare in the IR Assembler.

## Summary

| Item | Figure |
|---|---|
| Movers in their own BLAS (V1 two-level) | −14% to −17% gain (doors 118×, museum 1,024 people 105×, urban 108×) |
| Refit per block on SBP | ≤0.56 ms for 12k mover triangles. Fits in V1's 0.8 ms slot |
| Refit-only tree after 10 s / 60 s | museum 1,024 people: 68× / 26×. Needs a top-tree rebuild every ~0.25 s |
| Stale destroyed wall (V1 debt) | −39 dB in the next room |
| R1 doors as portal toggles | within ~1 dB of real door geometry. Rooms 118× → ~141× |
| R2 destruction as portal toggles + T8 debris | within 0.1 dB of truth, next block |
| R3 motion quantum (1 cm) | 3× fewer refits, no gain change |
| R4 scoped dirty flag | keeps 71–97.5% of the IR history through refits |

## Limits (flagged)

- Movers are boxes and flat panels. Real crowds are skinned meshes, which V1's refit covers as transforms per bone-group instance.
- Build and refit times come from an unoptimized simulator builder on a container CPU.
- The door law was fitted on one door and one room pair.
- Geometric acoustics only, so there is no diffraction around the door edge. V1's UTD unit adds that on top, and it would narrow the gap between the laws at small angles.
