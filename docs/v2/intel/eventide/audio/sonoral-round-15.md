# Sonoral™ V2, round 15: what T7 and T8 cost at bake time (measured), plus SoRT's Horizon Tail answers

**Status: Proposed.** Francis decides. The headline (~121× per die, Atom 32×, worst of five scenes) depends on two items SoRT runs only at bake time: **T7**, a binned-SAH acoustic BLAS, and **T8**, foliage baked as scattering volumes. This round measures what they cost. The tool is [`tools/bake_t7t8.c`](tools/bake_t7t8.c), with output in [`tools/bake_t7t8.out`](tools/bake_t7t8.out). It compiles SoRT's own builder and scenes (`sort/tools/locality/trace3.c`, leaf size 4, as in SoRT round 5), so the trees timed are the trees SoRT traced. It ran on one 2.1 GHz Xeon core (this container).

## 1. Measured build times (one core)

| Scene | Triangles | Median split (s) | T7 SAH (s) | SAH / median | BVH8 size, median → SAH |
|---|---|---|---|---|---|
| rooms (192 rooms) | 2.22 M | 5.86 | **12.28** | 2.1× | 15.5 → 17.2 MB (+11%) |
| museum | 1.07 M | 2.26 | **5.30** | 2.3× | 6.5 → 7.0 MB (+7%) |
| urban | 4.07 M | 9.05 | **20.61** | 2.3× | 23.7 → 28.9 MB (+22%) |
| office | 0.20 M | 0.39 | **0.89** | 2.3× | 1.4 → 1.3 MB (−11%) |
| forest, leaf cards | 1.92 M | 5.14 | **9.99** | 1.9× | 12.1 → 14.9 MB (+23%) |
| forest, **T8 volumes** | 0.95 M | 2.01 | **4.72** | 2.3× | 5.9 → 7.3 MB |

T7's SAH build runs at about **0.2 M triangles/s per core**, against 0.4–0.5 M for the median split. The size growth (−11% to +23%) matches SoRT's "8–22%".

## 2. What that means per zone

- **Rooms scene:** 12.3 s ÷ 192 rooms = **64 ms per room** on one core.
- **Against V1:** V1 states a bake of "about 4 s per reverb zone". T7 adds about **1.6%** to that. Next to the measured QEM decimation (5.1 s per 2.1 M-triangle zone, round 3), it adds about 1.3%.
- **Whole scenes:** the largest scene (urban, 4.1 M triangles) takes 20.6 s on one core. The binned-SAH build splits by subtree, so on 8 cores it is about 3–4 s. That estimate is not measured here; 4 cores were available, and the harness is single-threaded.
- **T8 makes the bake cheaper.** It halves the forest's triangle count (1.92 M → 0.95 M), so the T7 build drops from 10.0 s to 4.7 s. The T8 pass itself fits one ellipsoid shell per canopy or bush. That is a linear pass over the leaf cards, sub-second at this scale (estimate; in SoRT's harness the volumes are generated directly, 0.01 s). On a foliage scene T8 saves more bake time than it costs.

**Verdict.** "Bake-time only" holds. T7 costs tens of milliseconds per room and seconds per whole scene, and T8 is net negative on bake time. Neither changes V1's bake story ("The acoustic BLAS is a bake-time cost").

## 3. Runtime re-bake (X5, `acxSceneNeedsBake`)

Round 3 estimated a 50k-triangle re-bake region at ~15 ms on 8 cores, about 6 blocks, which is median-split speed. A T7 SAH rebuild of the same region is 50k ÷ 0.2 M/s = 0.25 s on one core, or about **40 ms (~15 blocks) on 8 cores** (scaled, not measured).

**Proposed rule:** runtime re-bakes use the median split, and the next full bake restores SAH. The tree is slightly worse for a few seconds after a runtime change. Path counts dip in that region only, and the IR stays correct. In Tier-Invariant mode the scene record fixes the builder (median on every tier), so the IR stays bit-exact.

## 4. SoRT's answers on Horizon Tail hardware (SoRT round 6, PR 691), folded into round 12

- **No new flag bit.** A portal is a reserved **"portal material"** entry in V1's material LUT, with the zone id in its payload. On a hit, the TE checks one bit of a 64-bit zone-residency mask that the driver writes each block. If the zone is resident, the hit is ignored, as with any-hit. If not, the path ends and its energy is accumulated. The leaf test is unchanged. This is better than round 12's flag bit because it costs zero bits per primitive.
- **SAH with portals:** measured +1% node visits and +6% leaf visits with 384 doorway portals, about 1.5% of the gain. The bake tool should split very large portals (street mouths, atria) into quads of about zone-cell size.
- **Energy per portal hit: 12–13 pJ** (SoRT), against the 17 pJ assumed in round 12. A path ends at most once, so this is under 3% of the ~600 pJ per path. Round 12's mW figures are about 25% high. They are kept as a safe bound.
- **Area variant:** the accumulators can live in the IR Assembler's existing per-band sum buffer, one slot per non-resident zone. This saves area, not energy.
- **T8** passed SoRT's accuracy check, so 121× / 32× stand.
