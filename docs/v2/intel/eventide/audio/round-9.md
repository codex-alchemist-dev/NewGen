# Sonoral™ and AcoustX V2, round 9: per-tier power at 125× and X28 Zone Streaming

> **REJECTED (Francis, Dec 18 2026).** Francis rejected every V2 proposal here for now: the work did not show a full V1 analysis. Nothing in this file is decided. The one decision Francis made himself still stands: the 8 KB Material LUT (128 materials × 16 bands, 32 custom slots per game; `sort/round-10-lut.md`). V1 audit: `software/V1-AUDIT.md`.


**Status: Proposed.** Francis decides. Figures come from [`sort/tools/pipeline_model.py`](sort/tools/pipeline_model.py), sections R8 and R9.

> **Superseded figures (round 14 read-back):** the 125× / 36× basis (SoRT round 4, three scenes) is replaced by 121× / 32× (SoRT round 5, five scenes). See the note in section 1 and [FIGURES.md](FIGURES.md). Locality comes from SoRT round 4 ([sort/round-4.md](sort/round-4.md)): Core ~125× and Atom ~36×, worst of three scenes. Both need T7, the SAH acoustic BLAS built at bake time.

## 1. Per-tier SoRT power by workload (replaces round 5 M3)

> **Moved to SoRT (Dec 18, Francis: all hardware belongs to SoRT).** This hardware section now lives in [sort/pipeline-and-power.md](sort/pipeline-and-power.md#1-per-tier-sort-power-by-workload-replaces-round-5-m3-from-audioround-9md). Sonoral cites it; it does not model hardware.

## 2. X28 Zone Streaming (AcoustX v1.3, proposed)

V1 loads one scene into the bLLC. V2's .ablx ([ablx-v2.md](ablx-v2.md)) is zone-structured, so the SoRT store can hold the listener's neighbourhood and stream the rest from main memory (ZAM, DDR6 or, on Atom, LPDDR6X; corrected Dec 18, see [sort/V2-REPORT.md](sort/V2-REPORT.md)).

| Figure | Value |
|---|---|
| One room (8,400 triangles × 33 B) | 271 KB |
| Refill one room from ZAM (≥5.5 GB/s, V1 HRTF load rate) | **50 µs**, 1/53 of a block |
| Resident set: S5 4 MB / Atom 1 MB store | 15 rooms / 3.8 rooms |
| Listener at 80 m/s crossing a 5 m room | 62 ms = 23 blocks; refill fits 1,240× over |
| Streaming energy (1 pJ/bit ZAM read, estimate) | 2.2 µW at 1 swap/s; 22 µW at 10 swaps/s |

**Residency policy (runs in the SoRT driver, HWTD-gated).**
1. Pin the listener's own zone.
2. Rank portal neighbours by time to reach (portal distance ÷ listener speed) and by audible energy through the portal (the X25 level prior × portal area).
3. Fill the store in that order and evict the lowest-ranked zone.
4. Titles can pin zones with `acxZonePin()`, for example a boss arena or a cutscene room.

**Horizon Tail.** A ray that leaves the resident geometry is not dropped. It ends at the portal and passes its energy to that zone's 64 B X25 prior (8-band RT60 plus level), which becomes a parametric late tail. The priors for every zone stay resident: 1,000 zones take 62 KB. The IR stays complete at every speed. Distant rooms are heard as the right reverberant tail, while nearby rooms keep full geometric detail.

**API sketch.**
```c
typedef struct acxZoneStreamDesc {
    uint32_t residentBudgetBytes;   /* 0 = whole store (default) */
    float    horizonMs;             /* look-ahead for ranking, default 250 */
    uint32_t pinnedZoneCount;
    const uint32_t *pinnedZones;
} acxZoneStreamDesc;
acxResult acxSceneSetZoneStreaming(acxScene, const acxZoneStreamDesc *);
acxResult acxZonePin(acxScene, uint32_t zoneId, bool pinned);
/* capability: ACX_CAP_ZONE_STREAMING; telemetry: zone swaps, Horizon Tail energy share */
```

**Tier-Invariant mode.** The resident set must be the same on every tier, or the IRs would differ. Invariant mode therefore uses the lowest tier's set (Atom, 3.8 rooms) on every tier, chosen with the same ranking. It builds on the X27 ACX_BUDGET_TIER_LOWEST pattern.

**Open, to measure.** The share of path steps that leave a 15-room or 3.8-room resident set, and so become Horizon Tail energy. Asked of SoRT (locality trace, three scenes).

V1 check: one binary, one header pair. Zone streaming is optional, and the default behaves like V1's whole-scene load wherever the scene fits.
