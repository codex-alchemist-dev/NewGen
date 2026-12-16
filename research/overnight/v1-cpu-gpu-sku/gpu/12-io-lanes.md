# I/O per SKU: PCIe lanes, iDP, Thunderbolt, Wi-Fi chips, storage path (all 107)

Research only, not V2; numbers only. Source: the committed SKU pages' I/O rows (parsed for all 107). Already logged and not repeated: DI-2 (iDP raw bandwidth), DI-3/MD-2 (TB5 vs TB6), DI-4 (USB 40 vs 80 Gbps).

## PCIe ladder (holds, monotonic by line)

| Line | Revision | Max lanes | Configurations |
|---|---|---|---|
| Atom / Atom Ultra / Core 500 | 6.0 | 16 | 1×8, 2×4 |
| Core i500 / Core Ultra | 6.0 | 28 | 1×16, 2×8 |
| Core Xeon (4 SKUs) | 6.0 | 64 | 1×16, 2×8, 4×4, 8×2 |
| X9-597HX, X9-599HKX | 7.0 (GPU interconnect) + 6.0 (storage) | 64 | same |

## Mismatches only

| # | Mismatch | SKUs |
|---|---|---|
| IO-1 (M) | **iDP "over PCIe 6.0 ×16×3" (48 lanes) on parts with 16 or 28 max lanes.** The display row cites 48 lanes, but the same page's "Max # of PCI Express Lanes" is 16 (Atom, Atom Ultra, Core 500) or 28 (i500, Ultra). Only the Xeons (64) can hold it. Reading: iDP rides its own display-tile lanes outside the general-purpose count, and the page could say so. | 101 (all but Xeon) |
| IO-2 (L) | **Wi-Fi chip count vs Killer tiles on Xeon.** The "WiFi Chips" row prints "2× X1 chips (8 bands total)" on all 6 Xeon SKUs, but the tile list has **1** Killer S1 tile (TC check). The row also names the chip "X1", where every other place says Killer S1. Atom Ultra DX (2 tiles, 2 chips) is consistent. | 6 |
| IO-3 (L) | **DirectStorage path through DDR6 on a part with no DDR6.** Core 500 prints "NVMe → DDR6 staging → ZAM runtime → Kache Kore", but Core 500 has ZAM only (DDR6 0 GB; "Max # of Memory Channels 2× ZAM"). | 12 (all Core 500) |
| IO-4 (L) | **Phones print "Thunderbolt Ports: Up to 4"** plus TB6 160/240 Gbps and DP 2.1b. Reading: the phone SoC supports a TB6/USB4 port class, but 4 ports is a laptop number. | 49 (all Atom/Atom Ultra) |

## Holds

- Storage: PCIe 6.0 NVMe ~24 GB/s on Core lines; UFS 5.0 ~7 GB/s on phones ("not an NVMe slot"). DI-5 already found this consistent.
- Cellular: present on every line except Core i500 ("Not present"), matching i500's "classic, no LP complexity" framing.
- PCIe 7.0 only on the two 4-E1080 X9 SKUs, matching the generator's rule (`skus/skus.md`).
