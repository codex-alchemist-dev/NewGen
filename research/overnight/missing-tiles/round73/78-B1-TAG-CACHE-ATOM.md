# Round 73: B1 tag cache for the Atom carve-out route

This is research only, and everything here is proposed. The script is `tag_cache.py` and its output is in `.out`. It follows round 72's open point: Atom has no ZAM, and LPDDR6's host-usable metadata bits are not public.

## Anchors (arXiv 2601.11786, "ARM MTE Performance in Practice", USENIX Security 2026)
- **Pixel 8** stores tags in reserved RAM, "roughly 3 % of physical memory (4/128)". On a cache miss it makes two independent reads, which "consumes more memory bandwidth".
  - SPEC CPU2006 geomean in ASYNC mode: 1.08× on the Perf core, 1.18× on Big, 1.08× on Little.
  - In SYNC mode: 1.56×, 1.23× and 1.14×.
- **AmpereOne** keeps tags in ECC bits (66 B lines). "Cache misses do not impose any performance penalties or bandwidth reductions." SYNC geomean is 1.03-1.10×.
- **Apple M5:** SYNC geomean 1.02×.

## Model (A)
- One 64 B tag line covers 32 data lines, 2 KB of data.
- 60 % of DRAM misses are streaming; their tags hit 31 times out of 32.
- The random part hits in proportion to tag-cache coverage over the working set (256 MB-1 GB).
- LPDDR6X costs 5 pJ/bit.
- Phone day: 4 h screen-on at 2 GB/s of misses, plus 20 h at 0.05 GB/s.

## Results (P9-599HF, 18.5 Wh)
| Tag cache | Tag hit rate | Extra DRAM reads per data miss | Phone-day cost |
|---|---|---|---|
| None (Pixel-style double read) | 0 % | 100 % | 0.36 Wh = **1.95 %** of the pack |
| 16 KB | ~58 % | ~42 % | 0.15 Wh = **0.81 %** |
| 64-256 KB | 58-59 % | ~41 % | 0.15 Wh = 0.79-0.81 % |
| Metadata route (AmpereOne-style) | n/a | 0 | **0** |

A 16 KB tag cache (~0.013 mm² at 0.1 µm²/bit, A) catches the streaming half. Larger caches add almost nothing, because random misses over a working set of hundreds of MB rarely reuse a tag line. The capacity cost of the carve-out is 0.88 GB of 28 GB.

## Answer
- **Metadata route, if JEDEC allows it:** zero bandwidth, energy or capacity cost. This matches AmpereOne's near-free MTE.
- **Carve-out route:** with a **16 KB tag cache**, about 0.8 % of the phone pack per day and 3.1 % of capacity. The performance hit would be near Pixel 8's ASYNC 1.08-1.18×. This is a real but acceptable cost.
- **Proposed:** design B1 for the metadata route, with the carve-out plus 16 KB tag cache as the fallback. Default to ASYNC (or ASYMM) checking on phones, because Pixel's SYNC numbers (up to 1.56× geomean) are too costly for a 0.3 W Efficiency budget.

## Trade-off up front
The carve-out route makes B1 cost the phone ~0.8 % of a day. Q17's Atom sub-point decides between the routes. The question is either what JEDEC allows for host metadata, or whether Intel/NewGen adds metadata bits to LPDDR6X, which V1 names as Atom's memory.

## Sources
- arXiv 2601.11786: https://arxiv.org/html/2601.11786v1

> **Update (round 82):** v1-hub-tiles/MEMORY-POWER.md derives LPDDR6X at 5.2-6 pJ/bit. The tag-cache route then costs ~0.83-0.96 % of the phone pack per day, not 0.8 %.

> **Update (round 92):** JEDEC LPDDR6 slides give the 288-bit packet as 256 data + 16 metadata + 16 DBI/link ECC/EDC. B1 tags can use 8 of the 16 metadata bits on Atom (assumes LPDDR6X keeps the packet), so the carve-out route becomes a fallback. See round92/97-LPDDR6-DDR6-METADATA-RECHECK.md.
