# 04 · Kache Kore™ (4 GB bLLC / L4)

Overnight research dossier, product research only. **G** grounded, **S** speculation.

## V1 baseline (hub section "Kache Kore™ How Intel Beats x3D"; there is no separate Kache page)
- "a dedicated 4 GB beyond-Last-Level Cache tile built on Intel 04A, directly connected to every tile on the SoC via FOveros 2.0 photonic short-path… cache at a scale that functions as cache-latency DRAM for the entire APU."
- "Where AMD's x3D tops out at 192 MB, Kache Kore™ delivers over 4,000 MB"; badges "4 GB", "×40 vs AMD 3D V-Cache size", "100% APU-unified (CPU + GPU + NPU)", "−70% DRAM round-trips for hot worksets". (Mistakes file: 192 MB is correct, Ryzen 9 9950X3D2.)
- Comparison bullets: V-Cache "CPU-only benefit", "Fixed allocation, no dynamic sharing"; Kache "HW Thread Director dynamically routes hot data".
- Gaming impact: 1% lows "Near-eliminated stutter", open world "Full zone held in bLLC", "GPU framebuffer caching", "Model weights cached in bLLC".
- ZAM page: Kache "~8 ns" hot access; Smart Memory Tiling pins mip levels and shader constants; MESH/BVH nodes stream in "sub-8ns".
- Decided (FRANCIS-DECISIONS, read only): **tiers = SRAM hot tier + IGZO 2T0C gain-cell tiers**; Kache stays central, never under GPUs; layout B6c, two stacked tiers in the central slot.

## Scan
| Item | Numbers | Link |
|---|---|---|
| Intel Nova Lake bLLC (real Intel name for the same idea) | 144 MB per compute tile, 288 MB on dual-tile parts, unlocked SKUs | [TPU](https://www.techpowerup.com/343285/intel-nova-lake-could-get-144-mb-cache-boost-from-bllc), [TweakTown](https://www.tweaktown.com/news/109430/intel-to-launch-4-versions-of-nova-lake-cpus-with-bllc-288mb-core-ultra-9-144mb-core-ultra-7/index.html) |
| AMD 9950X3D2 | 192 MB L3 | (V1 already right) |
| imec IGZO 2T0C | retention >10³ s, endurance >10¹¹, 14 nm gate length, BEOL-stackable | [imec](https://www.imec-int.com/en/articles/capacitor-less-igzo-based-dram-cell-excellent-retention-endurance-and-gate-length-scaling) |
| Footprint Cache (Jevdjic et al., ISCA 2013), Unison Cache (MICRO 2014), Alloy Cache (MICRO 2012), Banshee (MICRO 2017) | how to tag GB-scale caches | classic |
| Mockingjay (HPCA 2022), Hawkeye (ISCA 2016) | PC-based LLC replacement learned from Belady | classic |

Kache's 4 GB is ~14× Intel's own 288 MB bLLC; the story "Intel's counter-strike" now has real-world Intel lineage to point at.

## Speculation loops

### Loop 1 · The tag problem nobody sees (sim: `sims/kache_tags_zam_refresh.py`)
| Organisation | Tag entries | Tag + state | % of data |
|---|---|---|---|
| 64 B lines, per-line tags | 67 M | **256 MB** | 6.25% |
| 2 KB pages, 64 B sectors | 2.1 M | 22 MB | 0.54% |
| 4 KB pages, 64 B sectors | 1.05 M | 19 MB | 0.46% |

A per-line tag store for 4 GB is 256 MB of SRAM, bigger than any real bLLC. **Must be true for ~8 ns:** tags are page-sectored and the hot tag subset is in fast SRAM.

**Invention K1 · Sector Tags + Tag Lens (S, grounded parts).** 2 KB page tags with 64 B sector valid/dirty bits (Footprint-cache style, 22 MB total) kept **in the SRAM hot tier**, fronted by a 1–2 MB "Tag Lens" tag cache next to each photonic port. The IGZO tiers hold data only. Footprint predictors fetch only the sectors a page historically touches, so the 2 KB granularity costs no bandwidth.

### Loop 2 · Who gets the space?
**Invention K2 · Kache Lanes (S).** Hardware way/partition quotas per consumer class (CPU, each E1080, Druid, HNPU, BionzXR, Display), set by the HWTD per AFFINITY profile and per title (XeAPO already tunes "SBP / KPA residency policy"). Intel CAT (Cache Allocation Technology) is the real precedent. Keeps V1's "dynamic sharing" promise but stops a 4×E1080 frame from evicting the CPU's game logic.

**Invention K3 · Belady-trained replacement (G).** Mockingjay/Hawkeye-class PC- and stream-aware replacement, with the stream ID supplied by the fabric (which tile, which engine). Published gains over LRU on LLCs are typically several % IPC on memory-heavy code; at 4 GB the gain is in hit rate on streaming GPU/NPU data that would otherwise wash the cache.

### Loop 3 · Use the IGZO tier's superpower
IGZO 2T0C retention is ~10³ s (imec). DRAM needs refresh every 32–64 ms. So the IGZO tiers are close to refresh-free.

**Invention K4 · Still Kache (S).** In Supersaver the SRAM hot tier is power-gated and the IGZO tiers simply hold their contents with refresh every ~100 s (or not at all for clean data, which can be re-fetched). The whole 4 GB stays warm across sleep at near-zero power, so wake-from-Supersaver never re-warms from ZAM. Must be true: IGZO retention holds at Kache operating temperature (>85 °C) with margin; read is non-destructive in 2T0C (it is: separate read transistor).

### Loop 4 · Make it more than a cache
**Invention K5 · Kache Compute Lanes (S, grounded parts).** Simple near-cache engines on the Kache base: memset/memcpy/zero-fill (Intel DSA precedent), atomics for GPU/CPU shared counters, and BVH refit writes landing in place (ties V1's MESH/BVH "nodes stream into Kache"). Saves the photonic round trip for bulk moves.

**Invention K6 · Compressed residency (S, grounded parts).** Base-Delta-Immediate style compression on the IGZO tiers for GPU and NPU data (published compressed-cache work commonly reports 1.5–2× effective capacity on compressible data). "4 GB" stays the physical figure; effective capacity is a separate line, if Francis wants it.

## Verdicts (proposals, Francis decides)
| # | Item | Type | Strength |
|---|---|---|---|
| K1 | Sector Tags + Tag Lens | S (G parts) | Strong, it is required for ~8 ns at 4 GB |
| K2 | Kache Lanes | S (Intel CAT) | Strong |
| K3 | Belady-trained replacement | G | Medium |
| K4 | Still Kache | S | Strong, unique to the decided IGZO tier |
| K5 | Kache Compute Lanes | S | Medium |
| K6 | Compressed residency | S | Medium |
