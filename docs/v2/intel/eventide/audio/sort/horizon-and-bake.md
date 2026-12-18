# SoRT V2: Horizon Tail hardware and acoustic BLAS bake (moved from the Sonoral docs)

> **REJECTED (Francis, Dec 18 2026, 11:03 UTC).** Every unapproved proposal in this file is rejected; no new rounds. Francis's own picks still stand (8 KB LUT size, N2, N3, the "Go to ~85×" card as a target). See [V1-AUDIT.md](V1-AUDIT.md) for where this work missed or contradicted V1. Multiples here used the 210 mW TE peak as V1's baseline; V1-AUDIT §6 rebases them on V1's measured 118 mW (×0.562).

**Status: Proposed. Francis decides.** Horizon Tail portal hardware, leak shares, and T7/T8 bake-time measurements. These sections were written by the Sonoral/AcoustX thread on Dec 17–18 and moved here on Dec 18, when Francis ruled that SoRT owns all hardware (Sonoral = the open-source model, AcoustX = the Intel driver). Wording now speaks for SoRT. Figures are kept as written for the record; **the current figures are in [V2-REPORT.md](V2-REPORT.md) (rev 3)**, which supersedes them where they differ. Any Atom line below that mentions ZAM is wrong: V1 Atom and Atom Ultra have LPDDR6X only (no ZAM, no Kache Kore); see V2-REPORT.md §0.

### B1. The bake, measured (from `audio/sonoral-round-3.md`)

Measured on this container (one core of a 2.1 GHz Xeon). V1 states the bake as "roughly 4 s per reverb zone for the Tiefton FEM solve on a Core 500 development machine, plus the proxy build itself".

| Stage | Measured here | Notes |
|---|---|---|
| QEM decimation, 2.1 M → 8,400 triangles (V1's 250:1) | **5.1 s** (0.41 M triangles/s) | pyfqmr (fast quadric mesh reduction), one core |
| Diffraction-edge flagging on the proxy | **7.7 ms** (10,550 shared edges, 3,705 flagged at >20°) | dihedral test, NumPy |
| Low-frequency modal solve, 100 m³ room, 4,536 nodes, 48 modes | **0.37 s** | finite differences + shift-invert Lanczos (SciPy). Tiefton's own solve is FEM and belongs to Klangkerne |

Reading: the proxy build, not the modal solve, is the longest bake stage on a single core. Both parallelise by region.

**Data for SoRT S9 (runtime re-decimation on the Symbiotic BVH Pipeline, not on SoRT):** a 50,000-triangle destruction region at the measured rate takes 0.12 s on one core, about 46 blocks; spread over 8 CPU cores, about 15 ms, about **6 blocks** (linear scaling, estimate).

**Cross-thread note for Klangkerne (Tiefton).** In this coarse solve, 48 modes of a 100 m³ room reached only about 128 Hz, short of the 180 Hz crossover. V1's "48 biquad resonators" may not cover a small room up to 180 Hz. Klangkerne owns Tiefton and should check with its FEM.

### 1b. How much energy goes through the horizon (SoRT round 5, measured) (from `audio/sonoral-round-12.md`)

SoRT measured listener-out paths across five scenes (rooms, museum, urban, office, forest). Path energy is not weighted by source or by 1/r, so these are upper bounds.

| Resident set | 3 bounces | 16 bounces |
|---|---|---|
| N = 15 zones (S5 tiers) | 0.04–6.9% of path energy | 2.1–9.0% |
| N = 4 zones (Atom) | 10.5–18% | 21–57% |

On the S5 tiers, Horizon Tail is a minor term for early paths and a single-digit share for deep late paths. On Atom it carries real IR energy, so there the accuracy of the zone RT60 (the X25 traced value blended with the prior) is what counts. CTS family 9 ([acoustx-round-11.md](../acoustx-round-11.md)) is therefore mainly a test of the Atom tier. 13–24% of steps fall outside N = 4, so in section 2 read the 10–25% rows for Atom and the 1% row for S5 tiers.

### 2. Hardware path on SoRT (proposed; SoRT owns it) (from `audio/sonoral-round-12.md`)

1. **Portal proxies.** The bake writes each portal from the .ablx zones and portals section as one flagged quad in the resident BLAS. That adds one primitive per portal. T7's SAH build handles it like any leaf.
2. **Termination.** When a ray hits a portal proxy whose far zone is not resident, the TE ends the path there. When the far zone is resident, the proxy is transparent and the path continues as today.
3. **Accumulation.** For each portal, 8 band sums plus one energy-weighted length sum: 36 B. It uses integer (fixed-point) adds, so the order of addition doesn't matter. That keeps Tier-Invariant mode bit-exact (X19).
4. **Handoff.** At block end, each far zone gets one Horizon record of 40 B: zone id, portal id, t₀ (µs), G_b (8 × 16-bit) and the zone's RT60 prior (8 × 16-bit, from X25). With 64 zones × 4 listeners that is 10 KB per block (3.8 MB/s). This is the same order as the S7 stream Klangkerne already sized (8 KB per block).

| Cost (estimate) | Value |
|---|---|
| Energy per portal hit | ~17 pJ |
| 1% / 10% / 25% of 768k paths leaving the set (round-9 basis; ~3% lower at 743k) | 0.05 / 0.50 / 1.24 mW |
| Traversal those paths no longer spend (budget freed for more paths) | ~1 / 11 / 27 mW |
| Accumulator SRAM, 64 / 256 portals | 2.2 / 9.0 KB |
| Silicon | one flag bit per primitive, one accumulator bank |

Net: Horizon Tail frees more traversal energy than it costs at every leak rate. In practice HWTD reinvests the freed budget in more paths inside the resident set, where they add detail.

### 1. Measured build times (one core) (from `audio/sonoral-round-15.md`)

| Scene | Triangles | Median split (s) | T7 SAH (s) | SAH / median | BVH8 size, median → SAH |
|---|---|---|---|---|---|
| rooms (192 rooms) | 2.22 M | 5.86 | **12.28** | 2.1× | 15.5 → 17.2 MB (+11%) |
| museum | 1.07 M | 2.26 | **5.30** | 2.3× | 6.5 → 7.0 MB (+7%) |
| urban | 4.07 M | 9.05 | **20.61** | 2.3× | 23.7 → 28.9 MB (+22%) |
| office | 0.20 M | 0.39 | **0.89** | 2.3× | 1.4 → 1.3 MB (−11%) |
| forest, leaf cards | 1.92 M | 5.14 | **9.99** | 1.9× | 12.1 → 14.9 MB (+23%) |
| forest, **T8 volumes** | 0.95 M | 2.01 | **4.72** | 2.3× | 5.9 → 7.3 MB |

T7's SAH build runs at about **0.2 M triangles/s per core**, against 0.4–0.5 M for the median split. The size growth (−11% to +23%) matches SoRT's "8–22%".

### 2. What that means per zone (from `audio/sonoral-round-15.md`)

- **Rooms scene:** 12.3 s ÷ 192 rooms = **64 ms per room** on one core.
- **Against V1:** V1 states a bake of "about 4 s per reverb zone". T7 adds about **1.6%** to that. Next to the measured QEM decimation (5.1 s per 2.1 M-triangle zone, round 3), it adds about 1.3%.
- **Whole scenes:** the largest scene (urban, 4.1 M triangles) takes 20.6 s on one core. The binned-SAH build splits by subtree, so on 8 cores it is about 3–4 s. That estimate is not measured here; 4 cores were available, and the harness is single-threaded.
- **T8 makes the bake cheaper.** It halves the forest's triangle count (1.92 M → 0.95 M), so the T7 build drops from 10.0 s to 4.7 s. The T8 pass itself fits one ellipsoid shell per canopy or bush. That is a linear pass over the leaf cards, sub-second at this scale (estimate; in SoRT's harness the volumes are generated directly, 0.01 s). On a foliage scene T8 saves more bake time than it costs.

**Verdict.** "Bake-time only" holds. T7 costs tens of milliseconds per room and seconds per whole scene, and T8 is net negative on bake time. Neither changes V1's bake story ("The acoustic BLAS is a bake-time cost").

### 4. SoRT's answers on Horizon Tail hardware (SoRT round 6, PR 691), folded into round 12 (from `audio/sonoral-round-15.md`)

- **No new flag bit.** A portal is a reserved **"portal material"** entry in V1's material LUT, with the zone id in its payload. On a hit, the TE checks one bit of a 64-bit zone-residency mask that the driver writes each block. If the zone is resident, the hit is ignored, as with any-hit. If not, the path ends and its energy is accumulated. The leaf test is unchanged. This is better than round 12's flag bit because it costs zero bits per primitive.
- **SAH with portals:** measured +1% node visits and +6% leaf visits with 384 doorway portals, about 1.5% of the gain. The bake tool should split very large portals (street mouths, atria) into quads of about zone-cell size.
- **Energy per portal hit: 12–13 pJ** (SoRT), against the 17 pJ assumed in round 12. A path ends at most once, so this is under 3% of the ~600 pJ per path. Round 12's mW figures are about 25% high. They are kept as a safe bound.
- **Area variant:** the accumulators can live in the IR Assembler's existing per-band sum buffer, one slot per non-resident zone. This saves area, not energy.
- **T8** passed SoRT's accuracy check, so 121× / 32× stand.

### Bake (measured on this container, one 2.1 GHz Xeon core) (from `audio/FIGURES.md`)

| Stage | Measured |
|---|---|
| QEM decimation 2.1 M → 8,400 triangles (250:1) | **5.1 s** |
| Diffraction-edge flagging | **7.7 ms** |
| 48-mode low-frequency solve, 100 m³ room | **0.37 s** (V1 Tiefton FEM: ~4 s per zone) |
| 50k-triangle re-bake region on 8 CPU cores (estimate) | **~15 ms ≈ 6 blocks** |
| T7 SAH acoustic BLAS build (SoRT builder, one core) | **~0.2 M tris/s; 64 ms per room; 0.9–20.6 s per whole scene** (2.1–2.3× median split) |
| T8 foliage volumes | **halves forest triangles (1.92 → 0.95 M); SAH build 10.0 → 4.7 s** |

### 5. Bake (V1: "The acoustic BLAS is a bake-time cost") (from `audio/REPORT.md`)

All measured on one 2.1 GHz Xeon core, with SoRT's own builder and scenes for T7/T8.

| Stage | Measured |
|---|---|
| QEM decimation 2.1 M → 8,400 triangles | 5.1 s |
| Edge flagging | 7.7 ms |
| 48-mode low-frequency solve, 100 m³ | 0.37 s (V1 Tiefton FEM ~4 s per zone) |
| **T7 SAH tree** | ~0.2 M tris/s; **64 ms per room**; 0.9–20.6 s per whole scene; +1.6% on V1's ~4 s per zone |
| **T8 foliage volumes** | halves forest triangles; SAH build 10.0 → 4.7 s (net saving) |
| Runtime re-bake (X5) | median split (~15 ms for 50k triangles on 8 cores); SAH restored at the next full bake |

Verdict: the 121× headline is honestly "bake-time only".

---
