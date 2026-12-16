# Round 117: ST3 assumption audit (guaranteed-hibernate battery reserve, TB-memory SKUs)

Research only; everything here is proposed. Sources: round10/19 (ST3 origin, eADR-class), round18/28 (re-scoped: TB-scale hibernate, 83 s and ~0.9 Wh for 2 TB). Status **N**, confidence 0.7, value 1.40 (rank_all.out). Script: `st3_sweep.py` / `.out`.

## V1 check first (re-grepped every Intel/Eventide page)
- The only hit is the PSM page: CSME stays "active even during suspend, hibernate, or standby". V1 names no hibernate reserve, no critical-battery action and no hibernate time.
- V1 storage is "NVMe 3.0 ~24 GB/s sequential PCIe 6.0 ×4 · 2". **Not a re-proposal.**

## In short
- **The arithmetic is right; the rate assumption is not.** 2 TB at 24 GB/s is 85 s (round 18 said 83 s, a GB/GiB difference), and at ~40 W that is ~0.95 Wh. But 24 GB/s is V1's *sequential* figure. Real SSDs write that fast only into their SLC cache. Tom's Hardware measured a Samsung 9100 Pro 2 TB (PCIe 5) at ~12.9 GB/s inside a 226 GB cache, then "just below 1.9 GB/s" after it fills.
- **Applying that cache behaviour to V1's rate**, a full 2 TB image takes ~970 s and **~10.8 Wh**. Two striped SSDs (X9 has 2 ports) take ~430 s and ~4.8 Wh. Round 18's ~0.9 Wh holds only if the whole write stays fast.
- **The fix is the image size, which Windows already limits.** Windows writes only in-use memory: the hiberfile is "40% of physical memory" for full and "20%" for reduced. An image sized from in-use pages that fits in the SLC cache (≤~226-452 GB) takes 9-114 s and **0.1-1.3 Wh**. So ST3's ~1 Wh reserve holds when the image is capped to the cache. A full 2 TB dirty image is out of scope.
- **PH1-Z (r114) changes when ST3 fires.** At 10× refresh, holding 2 TB in self-refresh costs 0.13 W, so 1 Wh lasts ~7.7 h instead of ~47 min. Hibernate becomes the true critical-battery action, not routine overnight behaviour.
- **Verdict:** holds, re-scoped. The reserve is sized from in-use pages and capped to the SSD's fast-write window. Confidence 0.7 and value 1.40 are kept; no re-rank.

## Assumptions
| # | Assumption | Label | Check |
|---|---|---|---|
| 1 | 2 TB / 24 GB/s ≈ 85 s, ~0.95 Wh at 40 W | **G (arithmetic)** | round 18 said 83 s; the difference is GB/GiB. |
| 2 | Sustained 24 GB/s write for TB-scale images | **A, optimistic (fixed)** | 9100 Pro 2 TB: 12.9 GB/s in a 226 GB cache, ~1.9 GB/s after. A full 2 TB image takes ~970 s and ~10.8 Wh. |
| 3 | Only in-use memory is written | **G** | Windows hiberfile defaults: 40 % (full) / 20 % (reduced) of RAM. |
| 4 | Image capped to the SLC cache keeps the reserve ~1 Wh | **A (design)** | 0.1-1.3 Wh across cases (st3_sweep.out). |
| 5 | ~40 W during hibernate | **A** | Unchanged. |
| 6 | Free SSD space ≥ image | **A, carried** | Round 10 already flagged this. With a capped image it is hundreds of GB, not 2 TB. |
| 7 | PH1-Z makes hibernate rare | **E (r114)** | 2 TB at 10× refresh = 0.13 W. |

## Changes (proposed)
- ST3: reserve = f(in-use pages, SSD fast-write window), with the image capped at the cache size, using both NVMe ports on X9. Hibernate is the critical-battery action only. If the in-use set exceeds the cap, write the coldest pages earlier, while still on battery above the reserve.

## Sources
- Tom's Hardware, Samsung 9100 Pro SSD review (page 2, sustained write).
- TenForums, "Specify Hiberfile Type as Full or Reduced" (40 % / 20 % defaults).
- Round 14 floorplan ZAM SR (0.161 W/stack); round 114 PH1-Z.

> **Update (round 173):** #7 is reversed by r166's self-refresh floor. 2 TB at 10× refresh draws 0.19-0.94 W, so 1 Wh lasts ~1-5 h and overnight hibernation becomes routine. #5 storage share is grounded: 9100 PRO write is 7.2-8.8 W per drive, so 40 W is conservative. Impact 2.0 → 2.5. See round173/178.
