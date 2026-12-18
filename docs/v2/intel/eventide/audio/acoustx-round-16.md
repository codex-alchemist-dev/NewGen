# AcoustX V2, round 16: a fixed bake for the CTS

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed.** Francis decides. This is a small fix to the CTS 1.3 plan ([acoustx-round-11.md](acoustx-round-11.md)), prompted by round 15 ([sonoral-round-15.md](sonoral-round-15.md)).

## The problem

Path counts depend on the tree: a median split against T7's SAH build costs SoRT up to 2× (59× vs 125× on the worst scene). The IR depends on the paths. If each vendor baked the CTS golden scenes with its own tool, two conformant implementations could trace different trees. Families 2–3 (taps and band energy on deterministic specular paths) would still pass, because specular paths do not depend on the tree. But family 7 (determinism, bit-exact across tiers) and the path budgets behind family 6 (the deadline soak) would test the bake tool as well as the implementation.

## The fix

1. **The golden scenes ship pre-baked.** The CTS package contains each scene as a finished `.ablx`, baked once by acx-ref (X22) with a fixed builder (binned SAH, 16 bins, leaf size 4, the T7 configuration measured in round 15), a fixed seed and a recorded bake-tool version. Implementations load it as is. Loading never rebuilds the tree.
2. **The `.ablx` header records the bake identity:** builder id, leaf size, seed, bake-tool version, and a SHA-256 of the BLAS chunk. This fits the existing 64 B header's spare space, plus a 32 B hash ([ablx-v2.md](ablx-v2.md) header row).
3. **X30 `acxSceneGetBakeInfo()`** returns that identity plus a count of triangles rebuilt at runtime (X5). The CTS log records it for every run. Every family must report `runtimeRebakedTris = 0`, except a separate re-bake test.
4. **Vendor bake tools get their own family, 13 (Bake), held to a quality bar rather than bit-exactness.** A vendor's tool bakes the same source meshes. Its `.ablx` must load, pass the 0-leak traversal test (family 1), and give T30, EDT, C50 and C80 within one ISO 3382-1 JND of the golden bake. Vendors keep the freedom to build better trees, and titles keep identical results wherever the CTS asks for them.

## Cost

Baking the golden scenes is a one-off per spec revision. With round 15's T7 rate (~0.2 M triangles/s per core), the five SoRT scenes take about 49 s on one core, and the full 200-scene set takes minutes. That is small next to the 4.8 h acx-ref golden trace. Family 13 adds one bake plus one family-9-style metric run per scene, under 1 h per implementation.

## V1 check

V1: "The acoustic BLAS is a bake-time cost." That is unchanged. The CTS now pins which bake it measures, and the badge still certifies the implementation.
