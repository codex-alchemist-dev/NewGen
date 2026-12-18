# Sonoral™ V2, round 15: what T7 and T8 cost at bake time (measured), plus SoRT's Horizon Tail answers

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed.** Francis decides. The headline (~121× per die, Atom 32×, worst of five scenes) depends on two items SoRT runs only at bake time: **T7**, a binned-SAH acoustic BLAS, and **T8**, foliage baked as scattering volumes. This round measures what they cost. The tool is [`sort/tools/bake/t7t8.c`](sort/tools/bake/t7t8.c), with output in [`sort/tools/bake/t7t8.out`](sort/tools/bake/t7t8.out). It compiles SoRT's own builder and scenes (`sort/tools/locality/trace3.c`, leaf size 4, as in SoRT round 5), so the trees timed are the trees SoRT traced. It ran on one 2.1 GHz Xeon core (this container).

## 1. Measured build times (one core)

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/horizon-and-bake.md](sort/horizon-and-bake.md#1-measured-build-times-one-core-from-audiosonoral-round-15md). Sonoral cites it; it does not model hardware.

## 2. What that means per zone

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/horizon-and-bake.md](sort/horizon-and-bake.md#2-what-that-means-per-zone-from-audiosonoral-round-15md). Sonoral cites it; it does not model hardware.

## 3. Runtime re-bake (X5, `acxSceneNeedsBake`)

Round 3 estimated a 50k-triangle re-bake region at ~15 ms on 8 cores, about 6 blocks, which is median-split speed. A T7 SAH rebuild of the same region is 50k ÷ 0.2 M/s = 0.25 s on one core, or about **40 ms (~15 blocks) on 8 cores** (scaled, not measured).

**Proposed rule:** runtime re-bakes use the median split, and the next full bake restores SAH. The tree is slightly worse for a few seconds after a runtime change. Path counts dip in that region only, and the IR stays correct. In Tier-Invariant mode the scene record fixes the builder (median on every tier), so the IR stays bit-exact.

## 4. SoRT's answers on Horizon Tail hardware (SoRT round 6, PR 691), folded into round 12

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/horizon-and-bake.md](sort/horizon-and-bake.md#4-sorts-answers-on-horizon-tail-hardware-sort-round-6-pr-691-folded-into-round-12-from-audiosonoral-round-15md). Sonoral cites it; it does not model hardware.
