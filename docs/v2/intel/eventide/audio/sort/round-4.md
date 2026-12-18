# SoRT V2 round 4: three scenes, T3 accuracy, S6 clustering, S7 late reverb

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

Status: **Proposed, awaiting Francis.** Everything here is a pitch. Asked for by the coordinator (Dec 17): go ahead with S6 and S7; check T3 (bounce LOD) for accuracy on a curved or furnished room; and test the ~94× on at least two more scenes, with hit rates per scene and the worst scene's gain.

Tools (all in `tools/`):
- `locality/trace3.c`: now has three scenes, a binned-SAH tree build option, and the LOD skin.
- `locality/round4.out` and `locality/round4_sah.out`: hit rates with the round-3 tree build (median split) and with SAH.
- `locality/round4_gain.py` → `round4_gain.out` / `round4_sah_gain.out`: energy and gain. The model is unchanged from round 3: L0 0.02 / S5 or Atom store 0.05 / bLLC 0.4 / DRAM 4 pJ/bit, an 80 B node + 6 pJ logic per node visit, and a 40 B leaf block per leaf visit. The V1 reference is 210 mW for 6,144 paths per 2.67 ms block, which is 91.1 nJ per path.
- `locality/accuracy.c` + `echo_metrics.py`: the T3 echogram check.
- `locality/s7_high_order.out`: the deep-path runs.
- `s6/cluster.py` → `cluster.out`: source clustering.

Each config runs 198,000 paths per block with 3 bounces, and the first block is warm-up.

## 1. Three scenes

| Scene | What it is | Triangles (fine / coarse) | BVH8 (median / SAH) |
|---|---|---|---|
| 0. 192 rooms (rounds 2–3) | Box rooms with doorways and furniture | 2.22 M / 0.55 M | 15.5 / 17.2 MB |
| 1. **Vaulted museum** (new) | 6 × 4 halls, each 20 × 14 m: 9 m walls, a barrel vault, arched doorways, 10 round columns, display cases, round plinths and benches | 1.07 M / 0.17 M | 6.5 / 7.0 MB |
| 2. **Urban streets** (new, outdoor) | 10 × 10 blocks (30 m buildings, 12 m streets, 9–60 m tall), balconies, parked cars, round tree trunks with canopies, open sky (rays escape) | 4.07 M / 0.99 M | 23.7 / 28.9 MB |

Sources: in the museum they are spread across the halls. In the urban scene every source sits on a street.

### 1a. Same tree builder as round 3 (median split): the 94× does not hold

| Config | Rooms | Museum | Urban | Worst |
|---|---|---|---|---|
| Unsorted | 72× | 27× | 58× | 27× |
| R4 (round-2 sort) | 79× | 33× | 71× | 33× |
| **I** (T1 + T2 + T3 + 64 KB L0) | **94×** | **59×** | **86×** | **59× (museum)** |
| Atom K (path at a time) | 46× | 15× | 19× | 15× |
| Atom, wavefront | 49× | 22× | 26× | 22× |

L0 hit rates for config I are 96.6 / 91.3 / 92.9 %. Memory does not cause the museum's loss: it needs **86 node visits per path against 45** in the rooms, because a median-split tree over large open vaulted halls and columns is poor. Logic and L0 energy scale with that count.

### 1b. With an SAH-built tree (new item T7), every scene beats the old 94×

| Config | Rooms | Museum | Urban | **Worst** |
|---|---|---|---|---|
| Unsorted | 114× | 86× | 95× | 86× |
| R4 (round-2 sort) | 124× | 96× | 108× | 96× |
| **I** (T1 + T2 + T3 + 64 KB L0) | **145×** | **125×** | **126×** | **~125× (museum)** |
| I with stricter T3 (first-order segment also fine) | 130× | 109× | 112× | 109× |
| Atom K (path at a time) | 62× | 37× | 29× | 29× |
| **Atom, wavefront** | **64×** | **44×** | **36×** | **~36× (urban)** |

Details for config I with SAH:

| | Rooms | Museum | Urban |
|---|---|---|---|
| Node visits / leaf visits per path | 30.4 / 3.3 | 30.4 / 4.6 | 29.5 / 2.5 |
| R4 hits, L0 / S5 / bLLC (%) | 96.5 / 3.3 / 0.18 | 93.1 / 5.8 / 1.12 | 93.4 / 4.9 / 1.68 |
| Atom hits, L0 / store / DRAM (%) | 96.6 / 2.4 / 0.99 | 93.2 / 5.1 / 1.73 | 93.5 / 4.1 / 2.44 |
| Steps/s needed at full gain | 10.2 G (39 lanes) | 8.8 G (34) | 8.5 G (33) |

**T7. SAH tree build for the acoustic BLAS.**
- **What.** The bake tool and the Symbiotic BVH Pipeline build the acoustic BLAS with a binned surface-area heuristic instead of a median split.
- **V1 check.** No SoRT silicon. V1's "RT silicon never builds trees" holds: the static proxy is baked into `.ablx` offline ("The acoustic BLAS is a bake-time cost"), and refits stay on the pipeline. V1 names no build heuristic that I found.
- **Cost.** The tree grows 8–22% (rooms 15.5 → 17.2 MB, urban 23.7 → 28.9 MB), and SAH takes longer to bake.
- **Precedent.** MacDonald and Booth, "Heuristics for ray tracing using space subdivision" (Visual Computer, 1990). Wald, "On fast construction of SAH-based bounding volume hierarchies" (IEEE RT 2007). Every production GPU BVH builder uses SAH.

**What this changes:**
- **Headline per die across three scenes: ~125× V1 (worst scene), 145× best.** This needs T7, which costs no silicon. Without T7, the honest worst case is ~59×.
- **Lanes.** At 145× the rooms scene wants 39 lanes. A 36-lane die (round 3) caps that scene at ~134× V1's ray count, while each ray still costs 1/145 of V1's energy. Proposed: keep 36 lanes.
- **Atom.** With an SAH tree, wavefront beats path-at-a-time on every scene (64 / 44 / 36× against 62 / 37 / 29×), which reverses round 3 note 3. The trace order stays a per-tier mode that HWTD sets, using the store-miss counter as its telemetry. **Atom worst scene: ~36×** (round 3's 43× was one scene only).
- **Open city scenes cost the most bLLC/DRAM traffic** (1.7% of fetches on R4, 2.4% on Atom), because rays fly far over a 29 MB tree. They still gain ~126× on R4.

## 2. T3 bounce-LOD accuracy on a curved, furnished hall

Test room (`accuracy.c`):
- A 10 × 8 m hall with 4 m walls, a flattened barrel vault (5 m radius), 4 round columns and 8 furniture boxes.
- Fine proxy: 16,192 triangles. Coarse proxy: 3,664 (vault 32 → 8 segments, columns 16 → 4 sides).
- α = 0.12, 30% scattering, 400,000 paths, 60 bounces, receiver sphere 0.4 m.
- Metrics: T30, EDT, C50 and C80 (ISO 3382-1), plus energy error and correlation against the fine trace.

**Found and fixed: LOD leak.** When a path switches from the fine to the coarse proxy, its origin sits on the fine surface. Behind the coarse vault (which lies inside the fine one), that origin is outside the room. Without a fix, **22% of paths escaped.**

Fix: the **LOD skin**. On the switch bounce, the origin lifts off the surface by the proxy builder's fine-to-coarse Hausdorff bound (here ~0.10 m, set to 0.12 m). Escapes fell to 0.29% (fine trace: 0.05%). The bound is a number per BLAS that the bake tool already knows. Cost: one multiply-add at the switch.

| Case | T30 s | EDT s | C50 dB | C80 dB | Early 0–50 ms energy | Late 80–400 ms energy | Early correlation |
|---|---|---|---|---|---|---|---|
| Fine (reference) | 1.283 | 1.280 | −2.30 | +1.39 | — | — | 1 |
| Fine, other seed (noise) | 1.286 | 1.274 | −2.44 | +1.31 | −3.1% | −0.1% | 0.997 |
| **T3 as in config I** (source segment fine) | 1.301 (+1.4%) | 1.322 (+3.3%) | −2.24 | +1.15 | +0.5% | +2.6% | 0.956 |
| **T3 strict** (first-order segment fine too) | 1.302 (+1.5%) | 1.302 (+1.7%) | −2.14 | +1.39 | +4.5% | +1.8% | 0.978 |
| All coarse (T4) | 1.298 (+1.2%) | 1.319 (+3.0%) | −2.58 | +1.04 | −5.6% | +2.7% | 0.922 |

Just-noticeable differences (ISO 3382-1 Annex A): 5% for T30 and EDT, 1 dB for C50 and C80.

- **Every T3 and T4 metric is inside one JND.** The worst is EDT at +3.3% against a 5% JND. Late energy is within 3% (0.1 dB).
- T4 (all coarse) is also inside the JNDs on these metrics, but it smears the early arrivals: correlation is 0.92 against 0.96–0.98 for T3. That supports keeping V1's 250:1 for direct and first-order paths, which is what T3 does.
- Choose T3 strict over config I's T3? It buys early-pattern fidelity (correlation 0.978) for 13–16% of the gain (rooms 145 → 130×, museum 125 → 109×). **Proposed:** default to config I's T3, and let HWTD switch to strict when a title asks for it through listener.h. Francis's call.
- **Limit.** This is a geometric-acoustics reference, not a wave or listening test. Diffraction (UTD) runs on the fine proxy in both cases.

## 3. S6: source clustering (go-ahead from coordinator)

**V1 already has listener-rooted tracing** (listener.h is "listener-out"), so ray cost barely grows with source count. S6 adds only the **Source Cluster Unit** and the higher source count. It does not re-propose listener-out tracing.

Greedy, deterministic clustering (`s6/cluster.py`):
- Nearest source first. A source joins a cluster when its direction from the listener is within θ of the cluster's leader and its distance is within ratio R.
- Two scenes: the museum (120 × 56 m of halls) and an urban crowd (200 m radius, some sources on facades up to 20 m).

| Sources | θ / level tolerance | Museum voices | Urban voices |
|---|---|---|---|
| 256 | 5° / 2 dB | 128 | 144 |
| 1,024 | 2° / 1 dB | 605 | 622 |
| **1,024** | **5° / 2 dB** | **253** | **283** |
| 1,024 | 10° / 3 dB | 122 | 132 |
| 4,096 | 5° / 2 dB | 483 | 530 |
| 4,096 | 10° / 3 dB | 191 | 221 |

**What this says:**
- **1,024 sources fit in about 256 voices at 5° and 2 dB.** 256 is V1's largest per-tier source count (Xeon 500), so Klangkerne renders no more voices than V1 already allows.
- **4,096 sources fit in ~190–220 voices at 10° and 3 dB.** About 10° is the lateral localisation blur; the frontal blur is ~1–2°. A direction-weighted θ is the obvious refinement and is not modelled here.
- The tolerance can be a HWTD-set knob: the unit tightens θ until the voice count fills the budget.
- **Determinism.** Same order, same thresholds, same clusters on every tier, so V1's "a title tuned against one tier behaves identically" holds.

**Cost (estimates):**
- Each traced segment also tests the clustered sources, which sit as spheres in a small BVH8. 256 clusters × 16 B = 4 KB, which stays in L0. That is ~3 node visits, about **56 pJ per segment against ~210 pJ** for the scene. So **~1,000 sources costs ~25% of the ray energy**: config I drops from ~145× to ~115× on the rooms scene, as a rough figure.
- The unit itself is a sort plus a compare loop over ≤4,096 entries per block, roughly 4,096 × 256 dot products ≈ 1 M operations per 2.67 ms, ~0.4 G ops/s. That is small logic (estimate).
- **Cross-thread:** the per-voice cost lives in Klangkerne. With 256 voices it is unchanged from V1's top tier.

**Precedent:**
- Tsingos, Gallo, Drettakis, "Perceptual audio rendering of complex virtual environments" (SIGGRAPH 2004): clustering plus masking of hundreds of sources.
- Schissler and Manocha, "Interactive Sound Propagation and Rendering for Large Multi-Source Scenes" (ACM TOG 2016).

## 4. S7: geometric late reverb (go-ahead from coordinator)

Deep paths with config I and SAH, 50,000 paths per block (`s7_high_order.out`):

| Scene | Bounces | Node visits per path | R4 L0 / S5 / bLLC (%) | R4 energy per segment | Atom energy per segment |
|---|---|---|---|---|---|
| Rooms | 8 / 16 / 32 | 80 / 160 / 317 | 93.7 / 6.1 / 0.23 → 92.4 / 7.2 / 0.38 | ~215 pJ | 640–1,020 pJ |
| Museum | 8 / 16 / 32 | 83 / 168 / 334 | 88.0 / 10.9 / 1.09 → 85.4 / 14.2 / 0.42 | ~255 pJ | 1,100–1,530 pJ |
| Urban | 8 / 16 / 32 | 56 / 77 / 87 | 87.9 / 9.2 / 2.86 → 86.0 / 10.6 / 3.43 | 80–200 pJ (rays escape to the sky) | 745–1,400 pJ |

**What this says:**
- **Locality holds for deep paths.** On R4 the L0 hit rate stays at 85–94% out to 32 bounces, and cost per segment stays flat. A 32-bounce path costs 7–8 nJ on R4, against V1's 91 nJ for a 3-bounce path.
- **Budget example (estimate).** Keep V1's 6,144 three-bounce paths and add 2,048 thirty-two-bounce late paths per block. On the rooms scene that is 6,144 × 0.63 nJ + 2,048 × 6.95 nJ ≈ 3.9 + 14.2 = 18.1 µJ per 2.67 ms block, so **~6.8 mW** of traversal. V1 spends 210 mW on its 6,144 paths alone.
- **Atom** pays 4–6× more per segment (DRAM share 3–4.5% at 32 bounces). The late tail on Atom is a HWTD decision: fewer late paths, or a shorter path depth.
- **Hand-off unchanged:** per-band energy decay per listener and per zone goes to Klangkerne's FDN (cross-thread, as in round 1).

## 5. Summary for the coordinator

| Item | Figure | V1 rule touched |
|---|---|---|
| Worst-scene gain, config I, round-3 tree | ~59× (museum) | — |
| **Worst-scene gain, config I + T7 SAH tree** | **~125×** (best 145×) | None (bake-time only) |
| Atom worst scene, wavefront + T7 | ~36× | Same as round 3 |
| T3 accuracy | All ISO 3382 metrics within one JND. Needs the LOD skin (0.12 m) | None |
| S6 | 1,024 sources → ~256 voices at 5° / 2 dB. ~25% ray energy (est.) | V1 source caps (64/128/256) |
| S7 | 32-bounce paths at ~7 nJ each. 2,048 late paths ≈ 6.8 mW (est.) | V1's 3 bounces (deeper is new) |

## Limits (flagged)

- Synthetic scenes; clock-replacement caches; the per-bit energies and the 6 pJ logic figure are estimates, as in rounds 2–3.
- The SAH builder is a 16-bin top-down builder. Production builders (SBVH splits, wide collapses) would do somewhat better.
- The accuracy check is geometric acoustics against geometric acoustics. It is not a wave reference or a listening test.
- S6 uses fixed angle and level tolerances, not a full perceptual model (no masking).
